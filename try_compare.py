import sys
sys.path.insert(0, r'D:\ai-workers-bootcamp\learn-ai-at-work\skills\work-checker\scripts')
import check

# Try running compare with Markdown table column names
# The tables have columns: "Invoice", "Days overdue", "Stage reached", "Open amount", etc.
try:
    check.cmd_compare(
        None,  # args placeholder
        r'D:\ai-workers-bootcamp\learn-ai-at-work\step-05-behind-the-screen\work\reminder-list.md',
        r'D:\ai-workers-bootcamp\learn-ai-at-work\step-05-behind-the-screen\work\reminder-list-run-1.md',
        key='Invoice',
        key2='Invoice',
        value='Open amount',
        value2='Open amount',
        where2='days_overdue>=7',
        where2='age_band!=disputed',
        save=r'D:\ai-workers-bootcamp\learn-ai-at-work\step-05-behind-the-screen\work\checker-report-test.md'
    )
    print("Compare ran successfully")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()