import argparse
from routeros_diff.parser import RouterOSConfig


def run():
    parser = argparse.ArgumentParser(description="Compare two RouterOS exports")

    parser.add_argument("old", help="Old config file")
    parser.add_argument("new", help="New config file")

    parser.add_argument(
        "--report",
        action="store_true",
        help="Show drift report instead of migration script",
    )

    args = parser.parse_args()

    # ✅ CORRECT LOADER
    old = RouterOSConfig.from_file(args.old)
    new = RouterOSConfig.from_file(args.new)

    diff_output = old.diff(new)

    # NORMAL MODE (original behaviour)
    if not args.report:
        print(diff_output)
        return

    # REPORT MODE
    lines = diff_output.splitlines()

    section = None
    findings = []
    count = 0

    for line in lines:
        line = line.rstrip()

        if line.startswith("/"):
            section = line
            continue

        if line.startswith(("add ", "set ", "remove ")):
            count += 1
            findings.append((count, section, line))

    print("\n=== ROUTEROS DRIFT REPORT ===\n")
    print(f"Total differences: {count}\n")

    current_section = None
    for num, sec, cmd in findings:
        if sec != current_section:
            current_section = sec
            print(sec)

        print(f"  {num:03d}. {cmd}")