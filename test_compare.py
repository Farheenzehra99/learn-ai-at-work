import sys
sys.path.insert(0, r'D:\ai-workers-bootcamp\learn-ai-at-work\skills\work-checker\scripts')
import argparse

# Try just importing to check for errors
try:
    from check import cmd_compare
    print("cmd_compare imported successfully")
except Exception as e:
    print(f"Import error: {e}")

# Try running inspect first
try:
    sys.argv = ['check.py', 'inspect', r'D:\ai-workers-bootcamp\learn-ai-at-work\step-05-behind-the-screen\work\reminder-list.md']
    # Don't actually run it, just check import works
except:
    print("Setup OK")