import re
import getpass
import re
import getpass

def check_password(password):

    score = 0
    suggestions = []

    # Check password length
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 12 characters.")

    # Check uppercase letters
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add uppercase letters.")

    # Check lowercase letters
    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Add lowercase letters.")

    # Check numbers
    if re.search(r"[0-9]", password):
        score += 1
    else:
        suggestions.append("Add numbers.")

    # Check special characters
    if re.search(r"[^A-Za-z0-9]", password):
        score += 1
    else:
        suggestions.append("Add special characters.")

    # Check common passwords
    common_passwords = [
        "password",
        "12345678",
        "qwerty123",
        "admin123",
        "password123"
    ]

    if password.lower() in common_passwords:
        score = 0
        suggestions.append("This is a commonly used password.")

    # Display result
    print("\n----- PASSWORD ANALYSIS -----")

    if score <= 2:
        print("Strength: WEAK")
    elif score <= 4:
        print("Strength: MEDIUM")
    else:
        print("Strength: STRONG")

    print("Score:", score, "/ 6")

    if suggestions:
        print("\nSuggestions:")
        for suggestion in suggestions:
            print("-", suggestion)

    else:
        print("Good! No basic improvements identified.")

    print("-----------------------------")


# Main program
print("PASSWORD STRENGTH ANALYZER")

password = input("Enter your password: ")

check_password(password)
