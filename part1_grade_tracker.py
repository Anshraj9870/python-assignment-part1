# ===== TASK 1 =====
# In this task, I am cleaning student data and checking validity of names

raw_students = [
    {"name": "  ayesha SHARMA  ", "roll": "101", "marks_str": "88, 72, 95, 60, 78"},
    {"name": "ROHIT verma",       "roll": "102", "marks_str": "55, 68, 49, 72, 61"},
    {"name": "  Priya Nair  ",    "roll": "103", "marks_str": "91, 85, 88, 94, 79"},
    {"name": "karan MEHTA",       "roll": "104", "marks_str": "40, 55, 38, 62, 50"},
    {"name": " Sneha pillai ",    "roll": "105", "marks_str": "75, 80, 70, 68, 85"},
]

# Looping through each student
for student in raw_students:

    # Cleaning name (removing spaces and fixing case)
    clean_name = student["name"].strip().title()

    # Converting roll number to integer
    roll = int(student["roll"])

    # Splitting marks string into list
    marks_list = student["marks_str"].split(", ")
    marks = []

    # Converting marks from string to integer
    for m in marks_list:
        marks.append(int(m))

    # Checking if name contains only alphabets
    is_valid = True
    for word in clean_name.split():
        if not word.isalpha():
            is_valid = False
            break

    # Printing validation result
    if is_valid:
        print("Valid name")
    else:
        print("Invalid name")

    # Printing student details
    print("=" * 32)
    print(f"Student: {clean_name}")
    print(f"Roll No: {roll}")
    print(f"Marks  : {marks}")
    print("=" * 32)

    # Special case for roll 103
    if roll == 103:
        print(clean_name.upper())
        print(clean_name.lower())


# ===== TASK 2 =====
# This task calculates grades, total, average and takes user input

print("\n===== TASK 2 START =====\n")

student_name = "Ayesha Sharma"
subjects = ["Math", "Physics", "CS", "English", "Chemistry"]
marks = [88, 72, 95, 60, 78]

# Assigning grades based on marks
for i in range(len(subjects)):
    if marks[i] >= 90:
        grade = "A+"
    elif marks[i] >= 80:
        grade = "A"
    elif marks[i] >= 70:
        grade = "B"
    elif marks[i] >= 60:
        grade = "C"
    else:
        grade = "F"

    print(f"{subjects[i]} - {marks[i]} - {grade}")

# Calculating total and average
total = sum(marks)
avg = total / len(marks)

print("Total:", total)
print("Average:", round(avg, 2))

# Finding highest and lowest marks
max_marks = max(marks)
i_max = marks.index(max_marks)
print("Highest:", subjects[i_max], max_marks)

min_marks = min(marks)
i_min = marks.index(min_marks)
print("Lowest:", subjects[i_min], min_marks)


# User Input Loop
# Taking input from user to add new subjects
count = 0

while True:
    sub = input("Enter subject (or done):")

    # Exit condition
    if sub.lower() == "done":
        break

    mark_input = input("Enter marks: ")

    # Checking valid number input
    if not mark_input.isdigit():
        print("Invalid input")
        continue

    mark = int(mark_input)

    # Checking marks range
    if mark < 0 or mark > 100:
        print("Marks should be between 0 and 100")
        continue

    # Adding new subject and marks
    subjects.append(sub)
    marks.append(mark)
    count += 1

print("New subjects added:", count)

# Updated average after new inputs
total = sum(marks)
avg = total / len(marks)

print("Updated average:", round(avg, 2))


# ===== TASK 3 =====
# This task calculates class performance and finds topper

print("===== TASK 3 START =====")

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

topper_name = ""
topper_avg = -1

total_avg_sum = 0

# Loop through each student
for name, marks in class_data:

    # Calculating average
    avg = sum(marks) / len(marks)
    avg = round(avg, 2)

    total_avg_sum += avg

    # Checking pass/fail
    if avg >= 60:
        status = "Pass"
        pass_count += 1
    else:
        status = "Fail"
        fail_count += 1

    # Finding topper
    if avg > topper_avg:
        topper_avg = avg
        topper_name = name

    print(f"{name:<18} | {avg:<7.2f} | {status}")

print("\nPassed:", pass_count)
print("Failed:", fail_count)

print("Topper:", topper_name, topper_avg)

# Calculating class average
class_avg = total_avg_sum / len(class_data)
print("Class Average:", round(class_avg, 2))


# ===== TASK 4 =====
# This task performs string manipulation on essay

essay = "  python is a versatile language. it supports object oriented, functional, and procedural programming. python is widely used in data science and machine learning.  "

# Removing extra spaces
clean_text = essay.strip()
print("\nAfter removing spaces:")
print(clean_text)

# Converting to title case
title_text = clean_text.title()
print("\nTitle case:")
print(title_text)

# Counting 'python'
python_count = clean_text.count("python")
print("\n'python' appears:", python_count, "times")

# Replacing 'python' with 'Python 🐍'
new_text = clean_text.replace("python", "Python 🐍")
print("\nAfter replacement:")
print(new_text)

# Splitting into sentences
sentence_list = clean_text.split(". ")
print("\nSentence list:")
print(sentence_list)

# Printing numbered sentences
print("\nNumbered sentences:")

num = 1
for s in sentence_list:
    if not s.endswith("."):
        s = s + "."
    
    print(str(num) + ". " + s)
    num += 1


# Final note:
# This program demonstrates data cleaning, loops, conditions, and string manipulation