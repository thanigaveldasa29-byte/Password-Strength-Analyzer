import re
import math
import secrets
import string

# Common password list
COMMON_PASSWORDS = [
    "password",
    "123456",
    "12345678",
    "admin",
    "qwerty",
    "password123",
    "iloveyou"
]


# Password Strength Analyzer
def analyze_password(password):

    score = 0
    suggestions = []

    print("\n========== PASSWORD ANALYSIS ==========")

    # 1. Check password length
    if len(password) >= 12:
        score += 25
        print("Length: Good")
    elif len(password) >= 8:
        score += 15
        print("Length: Average")
        suggestions.append("Increase password length to at least 12 characters.")
    else:
        print("Length: Weak")
        suggestions.append("Use at least 12 characters.")

    # 2. Uppercase checking
    if re.search(r"[A-Z]", password):
        score += 15
        print("Uppercase: Yes")
    else:
        print("Uppercase: No")
        suggestions.append("Add uppercase letters.")

    # 3. Lowercase checking
    if re.search(r"[a-z]", password):
        score += 15
        print("Lowercase: Yes")
    else:
        print("Lowercase: No")
        suggestions.append("Add lowercase letters.")

    # 4. Number checking
    if re.search(r"[0-9]", password):
        score += 15
        print("Numbers: Yes")
    else:
        print("Numbers: No")
        suggestions.append("Add numbers.")

    # 5. Special character checking
    if re.search(r"[^a-zA-Z0-9]", password):
        score += 15
        print("Special Characters: Yes")
    else:
        print("Special Characters: No")
        suggestions.append("Add special characters.")

    # 6. Common password checking
    if password.lower() in COMMON_PASSWORDS:
        score = 0
        print("Common Password: YES")
        suggestions.append("Avoid commonly used passwords.")
    else:
        print("Common Password: No")
        score += 15

    # Password strength result
    print("\nScore:", score, "/ 100")

    if score < 40:
        print("Password Strength: WEAK")
    elif score < 70:
        print("Password Strength: MEDIUM")
    elif score < 90:
        print("Password Strength: STRONG")
    else:
        print("Password Strength: VERY STRONG")

    # Suggestions
    if suggestions:
        print("\nSuggestions:")
        for suggestion in suggestions:
            print("-", suggestion)
    else:
        print("\nExcellent! No basic improvements suggested.")

    # 7. Entropy estimation
    pool = 0

    if re.search(r"[a-z]", password):
        pool += 26

    if re.search(r"[A-Z]", password):
        pool += 26

    if re.search(r"[0-9]", password):
        pool += 10

    if re.search(r"[^a-zA-Z0-9]", password):
        pool += 33

    if pool > 0:
        entropy = len(password) * math.log2(pool)
        print("\nEstimated Entropy:", round(entropy, 2), "bits")


# Strong password generator
def generate_password():

    characters = string.ascii_letters + string.digits + string.punctuation

    password = ''.join(
        secrets.choice(characters) for _ in range(16)
    )

    return password


# Main program
while True:

    print("\n===================================")
    print("      PASSWORD STRENGTH ANALYZER")
    print("===================================")

    print("1. Check Password Strength")
    print("2. Generate Strong Password")
    print("3. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        password = input("\nEnter your password: ")

        if not password:
            print("Password cannot be empty.")
        else:
            analyze_password(password)

    elif choice == "2":

        new_password = generate_password()

        print("\nGenerated Strong Password:", new_password)

    elif choice == "3":

        print("\nExiting Password Analyzer...")
        break

    else:

        print("Invalid choice! Try again.")
