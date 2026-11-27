import sys

if len(sys.argv) > 1 and sys.argv[1] == "fail":
    print("Demo failure", file=sys.stderr)
    sys.exit(2)

print("Success")
