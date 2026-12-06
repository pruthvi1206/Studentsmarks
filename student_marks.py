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