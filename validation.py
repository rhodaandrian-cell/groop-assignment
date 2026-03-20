import re


def validate_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w{2,}$'
    return bool(re.match(pattern, email))


def validate_phone(phone):
    pattern = r'^07\d{8}$'
    return bool(re.match(pattern, phone))


def validate_password(password):
    if len(password) < 8:
        return False
    has_letter = bool(re.search(r'[a-zA-Z]', password))
    has_number = bool(re.search(r'\d', password))
    return has_letter and has_number


def check_registration(email, phone, password):
    print(f"Email:    {'Valid' if validate_email(email) else 'Invalid'}")
    print(f"Phone:    {'Valid' if validate_phone(phone) else 'Invalid'}")
    print(f"Password: {'Valid' if validate_password(password) else 'Invalid'}")


# Example usage
check_registration(
    email="john@example.com",
    phone="0712345678",
    password="pass1234"
)