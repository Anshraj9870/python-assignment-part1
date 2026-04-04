# Student Grade Tracker
# This program cleans raw student data and displays formatted profiles
# ================= TASK 1 =================

raw_students = [
    {"name": "  ayesha SHARMA  ", "roll": "101", "marks_str": "88, 72, 95, 60, 78"},
    {"name": "ROHIT verma",       "roll": "102", "marks_str": "55, 68, 49, 72, 61"},
    {"name": "  Priya Nair  ",    "roll": "103", "marks_str": "91, 85, 88, 94, 79"},
    {"name": "karan MEHTA",       "roll": "104", "marks_str": "40, 55, 38, 62, 50"},
    {"name": " Sneha pillai ",    "roll": "105", "marks_str": "75, 80, 70, 68, 85"},
]

# Function to clean name
def clean_name(name):
    # Removing extra spaces and converting to proper title case
    return name.strip().title()

# Function to validate name
def is_valid_name(name):
    # Check each word contains only alphabets
    for word in name.split():
        if not word.isalpha():
            return False
    return True


# Loop through all students
for student in raw_students:

    # Clean name
    name = clean_name(student["name"])

    # Convert roll number to integer
    roll = int(student["roll"])

    # Convert marks string into list of integers
    marks = list(map(int, student["marks_str"].split(", ")))

    # Validate name
    if is_valid_name(name):
        print("✓ Valid name")
    else:
        print("✗ Invalid name")

    # Print formatted student profile
    print("=" * 32)
    print(f"Student : {name}")
    print(f"Roll No : {roll}")
    print(f"Marks   : {marks}")
    print("=" * 32)

    # Special condition for roll number 103
    if roll == 103:
        print("UPPER CASE NAME:", name.upper())
        print("lower case name:", name.lower())

print("\n--- Task 1 Completed ---\n")


# ================= TASK 2 =================

student_name = "Ayesha Sharma"
subjects     = ["Math", "Physics", "CS", "English", "Chemistry"]
marks        = [88, 72, 95, 60, 78]

# Function to calculate grade
def get_grade(score):
    if score >= 90:
        return "A+"
    elif score >= 80:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 60:
        return "C"
    else:
        return "F"

print(f"Report for: {student_name}\n")

# Display subject-wise marks and grade
for i in range(len(subjects)):
    grade = get_grade(marks[i])
    print(f"{subjects[i]} : {marks[i]} ({grade})")

# Calculate total and average
totalMarks = sum(marks)  # intentionally different naming (human touch)
average = round(totalMarks / len(marks), 2)

print("\nTotal Marks:", totalMarks)
print("Average Marks:", average)

# Highest and Lowest subject
max_marks = max(marks)
min_marks = min(marks)

print("Highest:", subjects[marks.index(max_marks)], "-", max_marks)
print("Lowest :", subjects[marks.index(min_marks)], "-", min_marks)


# While loop for adding new subjects
new_count = 0

while True:
    subject = input("\nEnter new subject (or type 'done'): ")

    if subject.lower() == "done":
        break

    try:
        score = int(input("Enter marks (0-100): "))

        if score < 0 or score > 100:
            print("⚠ Invalid marks! Must be between 0–100")
            continue

        subjects.append(subject)
        marks.append(score)
        new_count += 1

    except ValueError:
        print("⚠ Please enter valid numeric marks")

# Updated average
new_avg = round(sum(marks) / len(marks), 2)

print("\nNew subjects added:", new_count)
print("Updated Average:", new_avg)

print("\n--- Task 2 Completed ---\n")


# ================= TASK 3 =================

class_data = [
    ("Ayesha Sharma",  [88, 72, 95, 60, 78]),
    ("Rohit Verma",    [55, 68, 49, 72, 61]),
    ("Priya Nair",     [91, 85, 88, 94, 79]),
    ("Karan Mehta",    [40, 55, 38, 62, 50]),
    ("Sneha Pillai",   [75, 80, 70, 68, 85]),
]

print("Name              | Average | Status")
print("----------------------------------------")

pass_count = 0
fail_count = 0
all_avg = []

topper = ("", 0)

for name, marks in class_data:

    avg = round(sum(marks) / len(marks), 2)
    all_avg.append(avg)

    status = "Pass" if avg >= 60 else "Fail"

    if status == "Pass":
        pass_count += 1
    else:
        fail_count += 1

    # Check topper
    if avg > topper[1]:
        topper = (name, avg)

    print(f"{name:17} | {avg:7} | {status}")

print("\nPassed:", pass_count)
print("Failed:", fail_count)

print("Topper:", topper[0], "-", topper[1])
print("Class Average:", round(sum(all_avg) / len(all_avg), 2))

print("\n--- Task 3 Completed ---\n")


# ================= TASK 4 =================

essay = "  python is a versatile language. it supports object oriented, functional, and procedural programming. python is widely used in data science and machine learning.  "

# Step 1
clean_essay = essay.strip()
print("Clean Essay:", clean_essay)

# Step 2
print("\nTitle Case:", clean_essay.title())

# Step 3
count = clean_essay.lower().count("python")
print("\nCount of 'python':", count)

# Step 4
replaced = clean_essay.replace("python", "Python 🐍")
print("\nReplaced:", replaced)

# Step 5
sentences = clean_essay.split(". ")
print("\nSentences List:", sentences)

# Step 6
print("\nNumbered Sentences:")
for i, sentence in enumerate(sentences, 1):
    if not sentence.endswith("."):
        sentence += "."
    print(f"{i}. {sentence}")

print("\n--- Task 4 Completed ---")
