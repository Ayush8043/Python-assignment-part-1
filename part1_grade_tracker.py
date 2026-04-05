# Student Grade Tracker - Part 1

# ================================
# TASK 1: Data Parsing & Cleaning
# ================================

raw_students = [
    {"name": "  ayesha SHARMA  ", "roll": "101", "marks_str": "88, 72, 95, 60, 78"},
    {"name": "ROHIT verma",       "roll": "102", "marks_str": "55, 68, 49, 72, 61"},
    {"name": "  Priya Nair  ",    "roll": "103", "marks_str": "91, 85, 88, 94, 79"},
    {"name": "karan MEHTA",       "roll": "104", "marks_str": "40, 55, 38, 62, 50"},
    {"name": " Sneha pillai ",    "roll": "105", "marks_str": "75, 80, 70, 68, 85"},
]

cleaned_students = []

for student in raw_students:
    name = student["name"].strip().title()
    roll = int(student["roll"])
    marks = [int(x) for x in student["marks_str"].split(", ")]

    is_valid = all(word.isalpha() for word in name.split())
    print("✓ Valid name" if is_valid else "✗ Invalid name")

    print("================================")
    print(f"Student : {name}")
    print(f"Roll No : {roll}")
    print(f"Marks   : {marks}")
    print("================================")

    cleaned_students.append({"name": name, "roll": roll, "marks": marks})

for student in cleaned_students:
    if student["roll"] == 103:
        print("\nSpecial Format:")
        print(student["name"].upper())
        print(student["name"].lower())


# ================================
# TASK 2: Marks Analysis
# ================================

student_name = "Ayesha Sharma"
subjects     = ["Math", "Physics", "CS", "English", "Chemistry"]
marks        = [88, 72, 95, 60, 78]

print("\nSubject-wise Grades:")

for i in range(len(subjects)):
    m = marks[i]

    if m >= 90:
        grade = "A+"
    elif m >= 80:
        grade = "A"
    elif m >= 70:
        grade = "B"
    elif m >= 60:
        grade = "C"
    else:
        grade = "F"

    print(f"{subjects[i]} : {m} ({grade})")

total = sum(marks)
average = round(total / len(marks), 2)

max_marks = max(marks)
min_marks = min(marks)

max_subject = subjects[marks.index(max_marks)]
min_subject = subjects[marks.index(min_marks)]

print("\nTotal:", total)
print("Average:", average)
print(f"Highest: {max_subject} ({max_marks})")
print(f"Lowest : {min_subject} ({min_marks})")

new_count = 0

while True:
    sub = input("\nEnter subject name (or 'done' to stop): ")

    if sub.lower() == "done":
        break

    mark_input = input("Enter marks (0-100): ")

    if not mark_input.isdigit():
        print("Invalid input! Must be numeric.")
        continue

    mark = int(mark_input)

    if mark < 0 or mark > 100:
        print("Invalid marks! Must be between 0 and 100.")
        continue

    subjects.append(sub)
    marks.append(mark)
    new_count += 1

new_avg = round(sum(marks) / len(marks), 2)

print("\nNew subjects added:", new_count)
print("Updated Average:", new_avg)


# ================================
# TASK 3: Class Performance
# ================================

class_data = [
    ("Ayesha Sharma",  [88, 72, 95, 60, 78]),
    ("Rohit Verma",    [55, 68, 49, 72, 61]),
    ("Priya Nair",     [91, 85, 88, 94, 79]),
    ("Karan Mehta",    [40, 55, 38, 62, 50]),
    ("Sneha Pillai",   [75, 80, 70, 68, 85]),
]

print("\nName              | Average | Status")
print("----------------------------------------")

pass_count = 0
fail_count = 0
averages = []

for name, marks in class_data:
    avg = round(sum(marks) / len(marks), 2)
    averages.append(avg)

    status = "Pass" if avg >= 60 else "Fail"

    if status == "Pass":
        pass_count += 1
    else:
        fail_count += 1

    print(f"{name:<18} | {avg:^7} | {status}")

top_avg = max(averages)
topper = class_data[averages.index(top_avg)][0]
class_avg = round(sum(averages) / len(averages), 2)

print("\nPassed:", pass_count)
print("Failed:", fail_count)
print(f"Topper: {topper} ({top_avg})")
print("Class Average:", class_avg)


# ================================
# TASK 4: String Manipulation
# ================================

essay = "  python is a versatile language. it supports object oriented, functional, and procedural programming. python is widely used in data science and machine learning.  "

clean_essay = essay.strip()
print("\nClean Essay:", clean_essay)

print("\nTitle Case:")
print(clean_essay.title())

print("\nCount of 'python':", clean_essay.count("python"))

print("\nReplaced:")
print(clean_essay.replace("python", "Python 🐍"))

sentences = clean_essay.split(". ")
print("\nSentences List:", sentences)

print("\nFormatted Sentences:")
for i, s in enumerate(sentences, 1):
    if not s.endswith("."):
        s += "."
    print(f"{i}. {s}")
