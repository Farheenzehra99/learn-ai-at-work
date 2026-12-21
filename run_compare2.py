import sys
import os

# Set up Python path
sys.path.insert(0, r'D:\ai-workers-bootcamp\learn-ai-at-work\skills\work-checker\scripts')

# Run the check.py script directly with the compare command
# We need to simulate the command-line arguments
import argparse

# Parse arguments the way check.py expects
parser = argparse.ArgumentParser(prog='check.py')
parser.add_argument('command', choices=['compare', 'total', 'inspect', 'ages', 'allocations', 'figures', 'stepcheck', 'files', 'selftest'])
parser.add_argument('first', nargs='?', help='First file (for compare)')
parser.add_argument('second', nargs='?', help='Second file (for compare)')
parser.add_argument('--key', help='Key column for comparison')
parser.add_argument('--key2', help='Key column for second file')
parser.add_argument('--value', help='Value column to compare')
parser.add_argument('--value2', help='Value column for second file')
parser.add_argument('--where', action='append', help='Filter for first file (repeatable)')
parser.add_argument('--where2', action='append', help='Filter for second file (repeatable)')
parser.add_argument('--save', help='Save report to file')

args = parser.parse_args()

if args.command == 'compare':
    if not args.first or not args.second:
        print("Error: compare requires first and second file arguments")
        sys.exit(1)
    if not args.key or not args.key2:
        print("Error: compare requires --key and --key2 arguments")
        sys.exit(1)
    if not args.value or not args.value2:
        print("Error: compare requires --value and --value2 arguments")
        sys.exit(1)
    
    # Run the compare command
    from check import cmd_compare
    args.where = args.where or []
    args.where2 = args.where2 or []
    
    try:
        cmd_compare(args)
        print(f"\nComparison complete. Report saved to: {args.save}")
    except Exception as e:
        print(f"Compare error: {e}")
        import traceback
        traceback.print_exc()
else:
    print(f"Unknown command: {args.command}")
    parser.print_help()