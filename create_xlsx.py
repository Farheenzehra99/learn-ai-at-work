import openpyxl
from openpyxl.utils import get_column_letter
from openpyxl.styles import Font
import csv
import zipfile

# Read the CSV data from the zip file
z = zipfile.ZipFile('step-02-three-deliverables/work/claude/figures.csv')
csv_data = z.read('figures.csv').decode('utf-8')
rows = list(csv.reader(csv.splitlines()))

# Parse header and data
header = rows[0]
data = rows[1:]

# Create workbook
wb = openpyxl.Workbook()

# ===========================
# Sheet 1: Invoices
# ===========================
ws_invoices = wb.active
ws_invoices.title = "Invoices"

# Write header
invoices_header = ['invoice_no', 'customer_id', 'customer', 'invoice_date', 'due_date', 'amount_open', 'days_overdue', 'age_band']
ws_invoices.append(invoices_header)

# Sort data by days_overdue oldest first (descending)
# days_overdue is column index 6 (0-based), convert to int, sort descending
data_sorted = sorted(data, key=lambda r: float(r[6]) if r[6] != 'disputed' else 9999, reverse=True)

# Write sorted data
for row in data_sorted:
    ws_invoices.append(row)

# Add filter to header row
from openpyxl.worksheet.filter import Filter
auto_filter = openpyxl.worksheet.autofilter.Autofilter(ref=f'A1:H{len(data_sorted)+1}')
ws_invoices.auto_filter = auto_filter

# Set column widths
for col_idx, col_name in enumerate(invoices_header, 1):
    ws_invoices.column_dimensions[get_column_letter(col_idx)].width = 22

# ===========================
# Sheet 2: Summary
# ===========================
ws_summary = wb.create_sheet("Summary")

# First, compute age band totals and disputed total using formulas referencing Invoices sheet
# Invoices sheet columns: A=invoice_no, B=customer_id, C=customer, D=invoice_date, E=due_date, F=amount_open, G=days_overdue, H=age_band
# age_band is column H (8th column)

# We need to determine the row range on Invoices sheet
last_invoice_row = len(data_sorted) + 1  # 1-based, including header row is 1, data starts at row 2

# Age band totals using SUMIF formulas
# The age bands are: 61-90, 31-60, 1-30, not yet due, disputed
# In the Invoices sheet, age_band column (H) contains these values

# Let me first figure out which rows correspond to which age band
# Actually, I'll use SUMIF formulas

# Get the total rows for each age band
# 61-90
ws_summary.cell(row=1, column=1, value="Age Band")
ws_summary.cell(row=1, column=2, value="Total Amount")
ws_summary.cell(row=1, column=3, value="Count")

# 61-90
ws_summary.cell(row=2, column=1, value="61-90")
# SUMIF: sum amount_open where age_band = "61-90"
# Invoices!H2:H{last_invoice_row} for age_band, Invoices!F2:F{last_invoice_row} for amount_open
ws_summary.cell(row=2, column=2).value = f'=SUMIF(Invoices!H$2:H${last_invoice_row},"61-90",Invoices!F$2:F${last_invoice_row})'
ws_summary.cell(row=2, column=3).value = f'=COUNTIF(Invoices!H$2:H${last_invoice_row},"61-90")'

# 31-60
ws_summary.cell(row=3, column=1, value="31-60")
ws_summary.cell(row=3, column=2).value = f'=SUMIF(Invoices!H$2:H${last_invoice_row},"31-60",Invoices!F$2:F${last_invoice_row})'
ws_summary.cell(row=3, column=3).value = f'=COUNTIF(Invoices!H$2:H${last_invoice_row},"31-60")'

# 1-30
ws_summary.cell(row=4, column=1, value="1-30")
ws_summary.cell(row=4, column=2).value = f'=SUMIF(Invoices!H$2:H${last_invoice_row},"1-30",Invoices!F$2:F${last_invoice_row})'
ws_summary.cell(row=4, column=3).value = f'=COUNTIF(Invoices!H$2:H${last_invoice_row},"1-30")'

# Not yet due
ws_summary.cell(row=5, column=1, value="not yet due")
ws_summary.cell(row=5, column=2).value = f'=SUMIF(Invoices!H$2:H${last_invoice_row},"not yet due",Invoices!F$2:F${last_invoice_row})'
ws_summary.cell(row=5, column=3).value = f'=COUNTIF(Invoices!H$2:H${last_invoice_row},"not yet due")'

# Disputed
ws_summary.cell(row=6, column=1, value="disputed")
ws_summary.cell(row=6, column=2).value = f'=SUMIF(Invoices!H$2:H${last_invoice_row},"disputed",Invoices!F$2:F${last_invoice_row})'
ws_summary.cell(row=6, column=3).value = f'=COUNTIF(Invoices!H$2:H${last_invoice_row},"disputed")'

# Grand total row
ws_summary.cell(row=7, column=1, value="Grand Total")
ws_summary.cell(row=7, column=2).value = f'=SUM(F2:F6)'  # Sum of the age band totals
ws_summary.cell(row=7, column=3).value = f'=SUM(G2:G6)'  # Sum of the counts

# Now add customer rows
# Get unique customers and their data
customers = {}
for row in data_sorted:
    cust_name = row[2]  # customer name
    amount = float(row[5]) if row[5] != '' else 0
    days = row[6]  # days_overdue
    
    if cust_name not in customers:
        customers[cust_name] = {'total_amount': 0, 'oldest_days': days, 'invoices': []}
    
    customers[cust_name]['total_amount'] += amount
    # oldest_days = maximum days_overdue (for positive values, largest = oldest; for all negative, highest = least old but still "oldest" in the data)
    try:
        day_val = float(days) if days.replace('.','',1).isday else float('inf')
        # For "oldest", we want the highest days_overdue value
        if customers[cust_name]['oldest_days'] is not None:
            day_val_num = float(days) if days.replace('.','',1).isdigit() else float('-inf')
            if day_val_num > float(customers[cust_name]['oldest_days']) if customers[cust_name]['oldest_days'] else True:
                customers[cust_name]['oldest_days'] = days
    except:
        pass

# Sort customers by oldest days overdue descending (oldest first)
# Actually, the instruction says "one row per customer with its total and its oldest days overdue"
# Let me sort by oldest days overdue descending
customer_list = sorted(customers.items(), key=lambda x: float(x[1]['oldest_days'].replace(',','.')) if x[1]['oldest_days'] and x[1]['oldest_days'] not in ['not yet due', 'disputed'] else float('-inf'), reverse=True)

# Write customer data starting from row 9 (after summary section)
row_start = 9
ws_summary.cell(row=row_start, column=1, value="Customer")
ws_summary.cell(row=row_start, column=2, value="Total Amount Open")
ws_summary.cell(row=row_start, column=3, value="Oldest Days Overdue")
row_start += 1

for cust_name, cust_data in customer_list:
    ws_summary.cell(row=row_start, column=1, value=cust_name)
    ws_summary.cell(row=row_start, column=2).value = cust_data['total_amount']
    ws_summary.cell(row=row_start, column=3, value=cust_data['oldest_days'])
    row_start += 1

# Add a grand total row for customers
ws_summary.cell(row=row_start, column=1, value="Grand Total (Customers)")
ws_summary.cell(row=row_start, column=2).value = f'=SUM(B9:B{row_start-1})'
ws_summary.cell(row=row_start, column=3).value = ""  # No grand oldest day makes sense

# Set column widths for summary sheet
ws_summary.column_dimensions['A'].width = 25
ws_summary.column_dimensions['B'].width = 22
ws_summary.column_dimensions['C'].width = 22

# Save workbook
wb.save('step-02-three-deliverables/work/claude/aged-receivables.xlsx')
print("Workbook created successfully!")

# Print the grand total cell locations for verification
print(f"\nGrand total formula is in cell F7 (sum of age band totals)")
print(f"Age band totals are in cells F2-F6")
print(f"Customer totals are in column B, rows 9 to {row_start-1}")
print(f"Customer grand total is in cell B{row_start}")
