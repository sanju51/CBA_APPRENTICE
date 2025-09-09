def validate(p):
    if len(p) < 8:
        return "Password must be at least 8 characters long."
    if not any(char.isdigit() for char in p):
        return "Password must contain at least one digit."
    if not any(char.isupper() for char in p):
        return "Password must contain at least one uppercase letter."
    if not any(char.islower() for char in p):
        return "Password must contain at least one lowercase letter."
    if not any(char in '!@#$%^&*()-_+=' for char in p):
        return "Password must contain at least one special character (!@#$%^&*()-_+=)."
    return "Password is valid."

p=input("Enter your password:")
r=validate(p)
print(r)