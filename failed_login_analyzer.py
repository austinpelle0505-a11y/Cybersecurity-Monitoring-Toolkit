# CYB 333 Final Project
# Cybersecurity Monitoring Toolkit
# Module 2: Failed Login Analyzer
# Author: Augustine Onyango

import re
import ipaddress
from collections import Counter
from datetime import datetime


def failed_login_analyzer():
    """Analyze authentication logs for suspicious login attempts."""

    print("\n=== FAILED LOGIN ANALYZER ===")
    print("Timestamp:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

    file_path = input("Enter the log file name: ").strip()

    # Alert threshold for failed login attempts.
    threshold = 3
    failed_attempts = Counter()

    try:
        # Read the authentication log line by line.
        with open(file_path, "r", encoding="utf-8") as log_file:
            for line in log_file:

                # Identify failed password attempts.
                if "failed password" in line.lower():

                    # Extract the source IP address.
                    match = re.search(r"\bfrom\s+(\S+)", line)

                    if match:
                        try:
                            ip = str(ipaddress.ip_address(match.group(1)))
                            failed_attempts[ip] += 1
                        except ValueError:
                            continue

        print("\n=== ANALYSIS RESULTS ===")
        print("Alert threshold:", threshold)
        print("Total failed attempts:", sum(failed_attempts.values()))
        print("Unique source IPs:", len(failed_attempts))

        suspicious_count = 0

        # Display IP addresses and failed attempt counts.
        for ip, count in failed_attempts.most_common():
            print(f"\nIP Address: {ip}")
            print(f"Failed Attempts: {count}")

            if count >= threshold:
                print("[ALERT] Suspicious login activity detected!")
                suspicious_count += 1
            else:
                print("[INFO] Below alert threshold.")

        print("\n=== SUMMARY ===")
        print("Suspicious IP addresses:", suspicious_count)

        if suspicious_count == 0:
            print("[PASS] No IP addresses reached the alert threshold.")

        print("Analysis completed:", datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"))

    except FileNotFoundError:
        print("[ERROR] Log file not found.")

    except PermissionError:
        print("[ERROR] Permission denied.")

    except (OSError, UnicodeError) as error:
        print("[ERROR]", error)


if __name__ == "__main__":
    failed_login_analyzer()
