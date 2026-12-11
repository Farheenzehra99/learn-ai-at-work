# Fact-Check — Bank Summary (human check)

**Every figure and policy claim in `bank-summary.md`, traced to source.**
**Checked by:** Farheen Zehra · **Date:** 2026-12-10

---

## Figures

| # | Figure in summary | Source | How I confirmed | OK? |
| --- | --- | --- | --- | --- |
| F1 | Total owed **36,878.25** | figures.csv `open_amount` sum | Added the column in spreadsheet: **36,878.25** | ✓ |
| F2 | Overdue total **17,765.64** | Sum of bands 1-30 + 31-60 + 61-90 + Over 90 | 12,441.91 + 3,908.97 + 1,414.76 + 0 = **17,765.64** | ✓ |
| F3 | Not yet due **18,028.55** | Band total | figures.csv filter age_band=Not yet due → **18,028.55** | ✓ |
| F4 | 1–30 days **12,441.91** | Band total | Filter → **12,441.91** | ✓ |
| F5 | 31–60 days **3,908.97** | Band total | Filter → **3,908.97** | ✓ |
| F6 | 61–90 days **1,414.76** | Band total | Filter → **1,414.76** | ✓ |
| F7 | Over 90 **0.00** | Band total | No invoices >90 → **0.00** | ✓ |
| F8 | Disputed **1,084.06** | INV-4199 open_amount | figures.csv → **1,084.06** | ✓ |
| F9 | Excluding disputed **35,794.19** | 36,878.25 − 1,084.06 | Calculator → **35,794.19** | ✓ |
| F10 | Harbourline total **10,211.79** | Customer total from figures.csv | Group-by sum → **10,211.79** | ✓ |
| F11 | 27.7% of receivables | 10,211.79 ÷ 36,878.25 | Calculator → 27.69% → **27.7%** | ✓ |
| F12 | Credit limit **25,000** | customers.csv C001 | Opened row → **25000** | ✓ |
| F13 | 40.8% of limit | 10,211.79 ÷ 25,000 | Calculator → 40.85% → **40.8%** | ✓ |
| F14 | Five overdue invoices (Harbourline) | figures.csv, days_overdue > 0 | INV-4141, 4161, 4193, 4207, 4238 = **5** (first draft said 4 — **caught and fixed**) | ✓ |
| F15 | Oldest 72 days | INV-4141 days_overdue | figures.csv → **72** | ✓ |
| F16 | Total past due incl. disputed **18,849.70** | 17,765.64 + 1,084.06 | Calculator → **18,849.70** (added after ChatGPT Finding 1/5) | ✓ |

---

## Policy claims

| # | Claim in summary | Policy section | What the policy says | OK? |
| --- | --- | --- | --- | --- |
| P1 | 7 days: friendly reminder email, Credit Controller | §5.1 | Table row: 7 / Friendly reminder email / Credit Controller | ✓ |
| P2 | 21 days: second reminder + statement, Credit Controller | §5.1 | 21 / Second reminder, with a statement / Credit Controller | ✓ |
| P3 | 35 days: phone call, Credit Controller | §5.1 | 35 / Phone call / Credit Controller | ✓ |
| P4 | 45 days: final notice, signed by Finance Manager | §5.1 + §11 | 45 / Final notice / Finance Manager; §11: "Final notice (45 days)… Sign and send" | ✓ |
| P5 | 60 days: hold threshold reached | §4.1 + §5.1 | §4.1 has **two** triggers: any invoice >60 days overdue, **or** balance >10% over credit limit; §5.1: 60 / Account placed on hold | ✓ (summary now states both triggers — added after ChatGPT Finding 2) |
| P6 | Hold until cause cleared or written payment plan; Finance Manager lifts | §4.4 | "Only the Finance Manager may lift a hold, and only when the cause in 4.1 has been cleared or a written payment plan has been agreed." | ✓ |
| P6b | Hold proposal chain: CC proposes, FM approves, Owner told same day if limit >10,000 | §4.3 | Section 4.3 approval process — **added to summary after ChatGPT Finding 2** | ✓ |
| P6c | Disputed invoice stops reminders; other invoices on same account still chased | §6.2 | §6.2 scope: reminders stop for the disputed invoice only — **added after ChatGPT extra point** | ✓ |
| P7 | Reminders never sent automatically; person sends | §5.3 | "No reminder may be sent by any tool automatically. A person reads and sends every customer message." | ✓ |
| P8 | Disputed invoices stop reminders until settled | §6.2 | "Reminders stop for a disputed invoice until the dispute is settled." | ✓ |

---

## Largest exposure cross-check

- Largest customer balance in figures.csv (group-by, my own): **Harbourline Hotels Group = 10,211.79** ✓
- Second: The Lantern Room 6,484.91; Third: Westgate 4,699.53 ✓ (summary correctly names Harbourline)
- Limit from customers.csv: **25,000** ✓

---

## Nothing extra

- Every figure above traced to figures.csv, customers.csv, or arithmetic from them. **No untraceable figure remains.**
- Every policy claim traced to the section cited. **No unsupported claim remains.**
- No invented trend/context ("improving", "stable") — none present.

---

**Checked by Farheen Zehra, 2026-12-10(re-checked after ChatGPT second opinion: F16, P6b, P6c added; F14 was the human-only catch). Only now could Rosa sign.**