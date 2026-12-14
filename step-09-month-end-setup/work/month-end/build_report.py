#!/usr/bin/env python3
"""Copperleaf month-end receivables report.

Follows work/month-end/instructions.md. It only reads the five input files and
writes one draft report next to this script. It sends nothing to anyone.

Usage:  python build_report.py 2026-11-02
"""
import argparse
import csv
import re
import sys
from collections import defaultdict
from datetime import date, timedelta
from decimal import Decimal, InvalidOperation
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]  # repo root: this file sits in step-09-.../work/month-end/
OUT = HERE / "october-report.md"
INPUTS = {
    "invoices": "copperleaf/invoices.csv",
    "payments": "copperleaf/payments-week-44.csv",
    "customers": "copperleaf/customers.csv",
    "policy": "copperleaf/policies/credit-and-collections-policy.md",
    "corrections": "step-09-month-end-setup/work/month-end/corrections.csv",
}
BANDS = ["Not yet due", "1-30 days", "31-60 days", "61-90 days", "Over 90 days"]


def stop(msg):
    # Stopping loudly beats a report that quietly rests on a bad input.
    print("STOP: " + msg, file=sys.stderr)
    sys.exit(1)


def fmt(x):
    return f"{x:,.2f}"


def read_csv(key, needed):
    path = ROOT / INPUTS[key]
    if not path.exists():
        stop(f"missing input file {INPUTS[key]}")
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if not set(needed) <= set(reader.fieldnames or []):
            stop(f"{INPUTS[key]} must have the columns {', '.join(needed)}")
        return list(reader)


def band(days_overdue):
    if days_overdue <= 0:
        return BANDS[0]
    for limit, name in ((30, BANDS[1]), (60, BANDS[2]), (90, BANDS[3])):
        if days_overdue <= limit:
            return name
    return BANDS[4]


def table(headers, rows):
    out = ["| " + " | ".join(headers) + " |", "| " + " | ".join("---" for _ in headers) + " |"]
    return out + ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    # The date is always passed in: the clock would make a re-run give a different report.
    ap.add_argument("run_date", help="run date as YYYY-MM-DD")
    try:
        run = date.fromisoformat(ap.parse_args().run_date)
    except ValueError:
        stop("the run date must look like 2026-11-02")

    # ---- Read the inputs -------------------------------------------------
    policy_path = ROOT / INPUTS["policy"]
    if not policy_path.exists():
        stop("missing input file " + INPUTS["policy"])
    policy_text = policy_path.read_text(encoding="utf-8")

    def policy_field(label):
        m = re.search(rf"^\|\s*{label}\s*\|\s*(.+?)\s*\|\s*$", policy_text, re.M)
        if not m:
            stop(f"cannot find '{label}' in the policy's header table")
        return m.group(1)

    version, effective = policy_field("Version"), policy_field("Effective from")

    cust_rows = read_csv("customers", ["customer_id", "name", "credit_limit", "payment_terms_days"])
    customers = {r["customer_id"]: {"name": r["name"], "limit": Decimal(r["credit_limit"]),
                                    "terms": int(r["payment_terms_days"])} for r in cust_rows}
    by_name = {c["name"].casefold(): cid for cid, c in customers.items()}

    inv_rows = read_csv("invoices", ["invoice_no", "customer_id", "invoice_date", "due_date",
                                     "amount", "amount_paid", "status"])
    inv, odd_terms = {}, []
    for r in inv_rows:
        if r["invoice_no"] in inv or r["customer_id"] not in customers or r["status"] not in ("Paid", "Open", "Disputed"):
            stop(f"invoices.csv has a duplicate, unknown customer or unknown status at {r['invoice_no']}")
        i = {"cust": r["customer_id"], "due": date.fromisoformat(r["due_date"]), "status": r["status"],
             "balance": Decimal(r["amount"]) - Decimal(r["amount_paid"])}
        # The file's due dates must agree with the current terms; flag any that do not.
        if date.fromisoformat(r["invoice_date"]) + timedelta(days=customers[r["customer_id"]]["terms"]) != i["due"]:
            odd_terms.append(r["invoice_no"])
        inv[r["invoice_no"]] = i

    pay_rows = read_csv("payments", ["payment_id", "date_received", "payer_name", "amount", "reference"])
    pays = {}
    for r in pay_rows:
        if r["payment_id"] in pays:
            stop(f"payments file repeats {r['payment_id']}")
        pays[r["payment_id"]] = {"date": r["date_received"], "payer": r["payer_name"],
                                 "amount": Decimal(r["amount"]), "ref": r["reference"]}
    # Earliest first, so when two payments hit one invoice the earlier one is the real one.
    order = sorted(pays, key=lambda p: (pays[p]["date"], p))

    corr_rows = read_csv("corrections", ["payment_id", "invoice_no", "amount", "confirmed_by", "date", "note"])

    def is_open(i):
        return i["status"] != "Paid" and i["balance"] > 0

    left = {p: pays[p]["amount"] for p in pays}  # money of each payment not yet applied
    applied, paid_now = [], set()

    def apply(pid, no, amt, how):
        inv[no]["balance"] -= amt
        left[pid] -= amt
        applied.append((pid, no, amt, how))
        paid_now.add(no)

    # ---- Person-confirmed corrections first (policy 8.1) -----------------
    # A bad row stops the run: guessing what a person meant is what 8.1 forbids.
    problems, confirmed = [], defaultdict(list)
    for n, r in enumerate(corr_rows, start=2):
        pid, no = r["payment_id"].strip(), r["invoice_no"].strip()
        try:
            amt = Decimal(r["amount"])
        except InvalidOperation:
            problems.append(f"corrections.csv line {n}: amount '{r['amount']}' is not a number")
            continue
        if pid not in pays or no not in inv or not is_open(inv[no]):
            problems.append(f"corrections.csv line {n}: {pid} or {no} is not in the inputs, or {no} is not open")
        elif not r["confirmed_by"].strip() or not r["date"].strip():
            problems.append(f"corrections.csv line {n}: no confirmed_by or date")
        elif amt <= 0 or amt > inv[no]["balance"] or amt > left[pid]:
            problems.append(f"corrections.csv line {n}: {fmt(amt)} does not fit {pid} or {no}")
        else:
            apply(pid, no, amt, f"confirmed by {r['confirmed_by'].strip()} on {r['date'].strip()}")
            confirmed[pid].append(no)
    if problems:
        stop("\n".join(problems))

    # ---- Exact matches for every other payment ---------------------------
    reasons = {}
    for pid in order:
        if pid in confirmed:
            continue
        p = pays[pid]
        refs = re.findall(r"INV-\d+", p["ref"])
        if len(refs) != 1 or p["ref"].strip() != refs[0]:
            reasons[pid] = "reference is not a single invoice number"
            continue
        no = refs[0]
        if no not in inv:
            reasons[pid] = f"{no} is not in invoices.csv"
        elif not is_open(inv[no]):
            reasons[pid] = f"{no} is already paid" + (" by an earlier payment (possible duplicate)" if no in paid_now else "")
        elif by_name.get(p["payer"].strip().casefold()) != inv[no]["cust"]:
            reasons[pid] = f"payer does not match the customer on {no}"
        elif p["amount"] != inv[no]["balance"]:
            reasons[pid] = f"amount differs from the {fmt(inv[no]['balance'])} open on {no}"
        else:
            apply(pid, no, p["amount"], "exact match")

    unalloc = []
    for pid in order:
        if left[pid] > 0:
            why = reasons.get(pid) or f"{fmt(pays[pid]['amount'])} received, {fmt(pays[pid]['amount'] - left[pid])} confirmed; the rest is held (8.1)"
            unalloc.append((pid, pays[pid]["payer"], left[pid], pays[pid]["ref"], why))

    # ---- Ageing, balances, holds -----------------------------------------
    open_inv = {no: i for no, i in inv.items() if is_open(i)}
    total_open = sum((i["balance"] for i in open_inv.values()), Decimal(0))
    bands = {b: Decimal(0) for b in BANDS}
    disputed = []
    for no, i in open_inv.items():
        if i["status"] == "Disputed":  # disputed invoices stay out of the bands (policy 6.2)
            disputed.append((no, i))
        else:
            bands[band((run - i["due"]).days)] += i["balance"]
    disputed_total = sum((i["balance"] for _, i in disputed), Decimal(0))

    balance, oldest = defaultdict(Decimal), defaultdict(int)
    for no, i in open_inv.items():
        balance[i["cust"]] += i["balance"]  # policy's "balance" counts everything owed, due or not
        oldest[i["cust"]] = max(oldest[i["cust"]], (run - i["due"]).days)

    holds = []
    for cid in sorted(balance):
        why = []
        if oldest[cid] > 60:
            why.append(f"an invoice is {oldest[cid]} days overdue")
        if balance[cid] > customers[cid]["limit"] * Decimal("1.10"):
            why.append(f"balance is {balance[cid] / customers[cid]['limit']:.0%} of the limit")
        if why:
            holds.append((cid, customers[cid]["name"], fmt(balance[cid]), fmt(customers[cid]["limit"]), "; ".join(why)))

    # Policy 5.1 sets final notice at 45 days overdue. Disputed invoices are never chased (5.2).
    notices = sorted(((run - i["due"]).days, no, i) for no, i in open_inv.items()
                     if i["status"] != "Disputed" and (run - i["due"]).days >= 45)
    top5 = sorted(balance, key=lambda c: balance[c], reverse=True)[:5]

    # ---- Totals must add up, or there is no report -----------------------
    received = sum((p["amount"] for p in pays.values()), Decimal(0))
    applied_total = sum((a[2] for a in applied), Decimal(0))
    unalloc_total = sum((u[2] for u in unalloc), Decimal(0))
    checks = [
        ("Bands + disputed = total open", sum(bands.values()) + disputed_total == total_open),
        ("Customer balances = total open", sum(balance.values()) == total_open),
        ("Applied + unallocated = payments received", applied_total + unalloc_total == received),
    ]
    if not all(ok for _, ok in checks):
        stop("the totals do not add up: " + "; ".join(n for n, ok in checks if not ok))

    # ---- Write the draft report ------------------------------------------
    corr_n = len(corr_rows)
    L = ["# Month-end receivables report", "", "**DRAFT for Rosa to review. Nothing has been sent to anyone.**", "",
         f"- **Run date:** {run:%A} {run.day} {run:%B %Y}",
         f"- **Policy:** `{INPUTS['policy']}`, version {version} (effective {effective})",
         f"- **Inputs:** `{INPUTS['invoices']}` ({len(inv_rows)} rows), `{INPUTS['payments']}` ({len(pay_rows)} rows), "
         f"`{INPUTS['customers']}` ({len(cust_rows)} rows), `{INPUTS['corrections']}` ({corr_n} rows, each confirmed by a person)",
         "", "## Total open", "", f"**{fmt(total_open)}** across {len(open_inv)} open invoices, after applying payments.",
         "", "## Open invoices by age (days past due date)", ""]
    L += table(["Band", "Total"], [(b, fmt(bands[b])) for b in BANDS]) + [""]
    L += ["## Disputed (kept out of the bands)", "", f"**{fmt(disputed_total)}**", ""]
    L += table(["Invoice", "Customer", "Due", "Balance"],
               [(no, customers[i["cust"]]["name"], i["due"], fmt(i["balance"])) for no, i in disputed]) + [""]
    L += ["## Unallocated payments (policy 8.1)", "", f"**{fmt(unalloc_total)}** held, not applied to any invoice.", ""]
    L += table(["Payment", "Payer", "Amount", "Reference", "Why held"],
               [(a, b, fmt(c), d, e) for a, b, c, d, e in unalloc]) + [""]
    L += ["## Five largest balances against credit limit", ""]
    L += table(["Customer", "Balance", "Limit", "% of limit"],
               [(customers[c]["name"], fmt(balance[c]), fmt(customers[c]["limit"]),
                 f"{balance[c] / customers[c]['limit']:.0%}") for c in top5]) + [""]
    L += ["## Accounts that meet the hold rule (policy 4.1)", "",
          "A person approves any hold; this list only proposes.", ""]
    L += (table(["Customer ID", "Customer", "Balance", "Limit", "Why"], holds) if holds else ["None."]) + [""]
    L += ["## Invoices at the 45-day final-notice stage (policy 5.1)", "",
          "Draft only. The Finance Manager signs and sends any final notice, outside this worker.", ""]
    L += (table(["Invoice", "Customer", "Due", "Days overdue", "Balance"],
                [(no, customers[i["cust"]]["name"], i["due"], d, fmt(i["balance"])) for d, no, i in notices])
          if notices else ["None."]) + [""]
    L += ["## Payments applied this run", ""]
    L += table(["Payment", "Invoice", "Amount", "Basis"], [(a, b, fmt(c), d) for a, b, c, d in applied]) + [""]
    L += ["## Totals check", ""] + [f"- {n}: {'OK' if ok else 'MISMATCH'}" for n, ok in checks]
    L += [f"- Payments received {fmt(received)} = applied {fmt(applied_total)} + unallocated {fmt(unalloc_total)}"]
    L += [f"- Due dates differing from invoice date + customer terms: {', '.join(odd_terms) if odd_terms else 'none'}", ""]
    OUT.write_text("\n".join(L), encoding="utf-8")
    print(f"Wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
