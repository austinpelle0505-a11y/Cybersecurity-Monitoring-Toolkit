# CYB 333 Final Project
# Cybersecurity Monitoring Toolkit
# Module 3: Password Strength Checker
# Author: Augustine Onyango

import string
import getpass
from datetime import datetime


def password_checker():
    """Evaluate password strength and provide recommendations."""

    print("\n=== PASSWORD STRENGTH CHECKER ===")
    print("Timestamp:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

    # Hide the password during user input.
    password = getpass.getpass("Enter a password to evaluate: ")

    if not password.strip():
        print("[ERROR] Password cannot be empty.")
        return

    score = 0
    recommendations = []

    # Check against a small list of common passwords.
    common_passwords = {
        "password", "password123", "123456", "12345678",
        "qwerty", "admin", "letmein", "welcome",
        "password123!", "admin123"
    }

    is_common = password.lower() in common_passwords

    # Evaluate password length.
    if len(password) >= 15:
        score += 2
    elif len(password) >= 8:
        score += 1
        recommendations.append("Use at least 15 characters.")
    else:
        recommendations.append("Increase password length.")

    # Check for uppercase letters.
    if any(char.isupper() for char in password):
        score += 1
    else:
        recommendations.append("Consider adding uppercase letters.")

    # Check for lowercase letters.
    if any(char.islower() for char in password):
        score += 1
    else:
        recommendations.append("Consider adding lowercase letters.")

    # Check for numbers.
    if any(char.isdigit() for char in password):
        score += 1
    else:
        recommendations.append("Consider adding numbers.")

    # Check for special characters.
    if any(char in string.punctuation for char in password):
        score += 1
    else:
        recommendations.append("Consider adding special characters.")

    # Classify password strength.
    print("\n=== PASSWORD ANALYSIS RESULTS ===")
    print("Password length:", len(password))
    print("Strength score:", score, "/ 6")

    if is_common or len(password) < 8:
        print("[ALERT] Password Strength: WEAK")
    elif score <= 2:
        print("[ALERT] Password Strength: WEAK")
    elif score <= 4 or len(password) < 15:
        print("[WARNING] Password Strength: MODERATE")
    else:
        print("[PASS] Password Strength: STRONG")

    if is_common:
        recommendations.append("Avoid commonly used passwords.")

    # Display security recommendations.
    print("\n=== RECOMMENDATIONS ===")

    if recommendations:
        for recommendation in recommendations:
            print("-", recommendation)
    else:
        print("All demonstration criteria satisfied.")

    print("- Use a unique password for every account.")
    print("- Consider using a password manager.")
    print("- Enable multifactor authentication when available.")

    print("\nAnalysis completed:", datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"))


if __name__ == "__main__":
    password_checker()
