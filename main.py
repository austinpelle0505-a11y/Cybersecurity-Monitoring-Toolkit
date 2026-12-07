# CYB 333 Final Project
# Cybersecurity Monitoring Toolkit
# Module 4: Main Menu Integration
# Author: Augustine Onyango

from datetime import datetime
from file_integrity import file_integrity_monitor
from failed_login_analyzer import failed_login_analyzer
from password_checker import password_checker


def main():
    """Display the main menu and launch security tools."""

    while True:
        print("\n" + "=" * 50)
        print("     CYBERSECURITY MONITORING TOOLKIT")
        print("          CYB 333 - Final Project")
        print("=" * 50)

        print("Timestamp:", datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"))

        print("\n[1] File Integrity Monitor")
        print("[2] Failed Login Analyzer")
        print("[3] Password Strength Checker")
        print("[4] Exit Application")

        choice = input("\nEnter your selection (1-4): ").strip()

        try:
            # Launch the selected security module.
            if choice == "1":
                file_integrity_monitor()

            elif choice == "2":
                failed_login_analyzer()

            elif choice == "3":
                password_checker()

            elif choice == "4":
                print("\n[INFO] Toolkit closed successfully.")
                print("Thank you for using the toolkit.")
                break

            else:
                print("\n[ERROR] Invalid selection.")
                print("Please select a number from 1 to 4.")
                continue

        except Exception as error:
            print("\n[ERROR] An unexpected error occurred:", error)

        input("\nPress Enter to return to the main menu...")


# Start the application.
if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n[INFO] Application terminated safely.")
