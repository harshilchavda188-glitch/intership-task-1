import csv

# File names
csv_file = "students.csv"
output_file = "student_report.txt"

students = []
total_age = 0

# Read CSV file
with open(csv_file, mode="r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        students.append(row["Name"])
        total_age += int(row["Age"])

# Calculate statistics
total_students = len(students)
average_age = total_age / total_students if total_students > 0 else 0

# Create report
report = f"""
STUDENT REPORT
==============

Total Students: {total_students}
Average Age: {average_age:.2f}

Student List:
"""

for student in students:
    report += f"- {student}\n"

# Display output
print(report)

# Save to text file
with open(output_file, "w", encoding="utf-8") as file:
    file.write(report)

print(f"Report saved to '{output_file}'")