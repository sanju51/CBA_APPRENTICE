print("=== User Profile System ===")
name = input("Enter your name: ")
age = int(input("Enter your age: "))
height = float(input("Enter your height (in meters): "))
is_student = input("Are you a student? (yes/no): ").lower() == 'yes'

print("\n--- User Profile ---")
print(f"Name: {name}")
print(f"Age: {age} years old")
print(f"Height: {height} meters")
print(f"Student Status: {'Yes' if is_student else 'No'}")