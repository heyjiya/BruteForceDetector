
from collections import defaultdict
from pathlib import Path
from datetime import datetime

THRESHOLD = 5

# Find the log file in the same folder as this Python file
LOG_FILE = Path(__file__).parent / "login_logs.txt"


def analyze_logs():

    failed_attempts = defaultdict(int)
    successful_logins = defaultdict(int)

    print("\n====================================")
    print("     BRUTE FORCE DETECTION SYSTEM")
    print("====================================")

    # Check whether the log file exists
    if not LOG_FILE.exists():
        print("Error: login_logs.txt file not found!")
        return

    # Read login records
    with open(LOG_FILE, "r") as file:
        logs = file.readlines()

    # Process each login record
    for log in logs:

        log = log.strip()

        if not log:
            continue

        parts = log.split(" - ")

        if len(parts) != 2:
            print("Invalid record skipped:", log)
            continue

        ip_address = parts[0].strip()
        status = parts[1].strip().upper()

        if status == "FAILED":
            failed_attempts[ip_address] += 1

        elif status == "SUCCESS":
            successful_logins[ip_address] += 1

        else:
            print("Unknown status skipped:", log)

    # Display security report
    print("\nSECURITY REPORT")
    print("------------------------------------")
    print("Generated:", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))

    all_ips = sorted(set(failed_attempts) | set(successful_logins))

    if not all_ips:
        print("\nNo valid login records found.")

    for ip in all_ips:

        failed = failed_attempts[ip]
        successful = successful_logins[ip]

        print("\nIP Address:", ip)
        print("Failed Attempts:", failed)
        print("Successful Logins:", successful)

        if failed >= THRESHOLD:
            print("Result: ALERT! Suspicious Activity Detected")

        else:
            print("Result: Normal Activity")

    print("\n====================================")
    print("         ANALYSIS COMPLETED")
    print("====================================")


if __name__ == "__main__":
    analyze_logs()
