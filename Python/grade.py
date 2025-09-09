print("=== Grade Calculator ===")
subject1 = float(input("Enter grade for Subject 1: "))
subject2 = float(input("Enter grade for Subject 2: "))
subject3 = float(input("Enter grade for Subject 3: "))

# Calculate average
average = (subject1 + subject2 + subject3) / 3

# Determine letter grade
if average >= 90:
    letter_grade = 'A'
elif average >= 80:
    letter_grade = 'B'
elif average >= 70:
    letter_grade = 'C'
elif average >= 60:
    letter_grade = 'D'
else:
    letter_grade = 'F'

print(f"\nAverage Grade: {average:.2f}")
print(f"Letter Grade: {letter_grade}")