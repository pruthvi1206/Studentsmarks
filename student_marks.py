# Student Marks Management System
# Initial Version

print("====================================")
print("     STUDENT MARKS MANAGEMENT")
print("====================================")

# Accept student details
usn = input("Enter Student USN: ")
name = input("Enter Student Name: ")

# Accept marks in three subjects
print("\nEnter marks for three subjects:")

subject1 = float(input("Subject 1: "))
subject2 = float(input("Subject 2: "))
subject3 = float(input("Subject 3: "))

# Display student details
print("\n========== STUDENT DETAILS ==========")
print("Student USN:", usn)
print("Student Name:", name)

print("\n========== SUBJECT MARKS ============")
print("Subject 1:", subject1)
print("Subject 2:", subject2)
print("Subject 3:", subject3)

print("====================================")
total = subject1 + subject2 + subject3

print("Total Marks:", total)
# Calculate percentage
percentage = (total / 300) * 100

print("Percentage:", percentage, "%")

# Check subject-wise Pass or Fail
print("\n========== SUBJECT RESULTS ==========")

if subject1 >= 35:
    print("Subject 1: PASS")
else:
    print("Subject 1: FAIL")

if subject2 >= 35:
    print("Subject 2: PASS")
else:
    print("Subject 2: FAIL")

if subject3 >= 35:
    print("Subject 3: PASS")
else:
    print("Subject 3: FAIL")

    # Display overall result
print("\n========== OVERALL RESULT ==========")

if subject1 >= 35 and subject2 >= 35 and subject3 >= 35:
    print("Overall Result: PASS")
else:
    print("Overall Result: FAIL")