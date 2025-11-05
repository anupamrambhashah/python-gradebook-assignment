# -----------------------------
# Gradebook Program
# Author: Your Name
# -----------------------------

# Task 1: Data Input and Storage
def input_student_data():
    """Take input for student names and marks and store them in a dictionary."""
    marks = {}
    n = int(input("Enter number of students: "))
    for i in range(n):
        name = input(f"Enter name of student {i+1}: ")
        score = float(input(f"Enter marks for {name}: "))
        marks[name] = score
    return marks


# Task 3: Statistical Analysis Functions
def calculate_average(marks_dict):
    """Return average of all marks."""
    return sum(marks_dict.values()) / len(marks_dict)


def calculate_median(marks_dict):
    """Return median of marks."""
    scores = sorted(marks_dict.values())
    n = len(scores)
    if n % 2 == 1:
        return scores[n // 2]
    else:
        return (scores[n // 2 - 1] + scores[n // 2]) / 2


def find_max_score(marks_dict):
    """Return maximum score and corresponding student."""
    name = max(marks_dict, key=marks_dict.get)
    return name, marks_dict[name]


def find_min_score(marks_dict):
    """Return minimum score and corresponding student."""
    name = min(marks_dict, key=marks_dict.get)
    return name, marks_dict[name]


def display_statistics(marks_dict):
    """Display average, median, max and min."""
    print("\n----- Statistical Analysis -----")
    print(f"Average Marks: {calculate_average(marks_dict):.2f}")
    print(f"Median Marks: {calculate_median(marks_dict):.2f}")
    max_name, max_score = find_max_score(marks_dict)
    min_name, min_score = find_min_score(marks_dict)
    print(f"Highest Score: {max_score} ({max_name})")
    print(f"Lowest Score: {min_score} ({min_name})")
    print("--------------------------------")


# Task 4: Grade Assignment and Distribution
def assign_grades(marks_dict):
    """Assign grades based on marks."""
    grades = {}
    for name, score in marks_dict.items():
        if score >= 90:
            grades[name] = 'A'
        elif score >= 80:
            grades[name] = 'B'
        elif score >= 70:
            grades[name] = 'C'
        elif score >= 60:
            grades[name] = 'D'
        else:
            grades[name] = 'F'
    return grades


def grade_distribution(grades_dict):
    """Count number of students in each grade."""
    distribution = {}
    for g in grades_dict.values():
        distribution[g] = distribution.get(g, 0) + 1
    print("\n----- Grade Distribution -----")
    for grade, count in distribution.items():
        print(f"Grade {grade}: {count} student(s)")
    print("------------------------------")


# Task 5: Pass/Fail Filter with List Comprehension
def pass_fail_list(marks_dict):
    """Separate pass and fail students using list comprehension."""
    passed_students = [name for name, m in marks_dict.items() if m >= 40]
    failed_students = [name for name, m in marks_dict.items() if m < 40]

    print("\n----- Pass/Fail Summary -----")
    print(f"Passed Students ({len(passed_students)}): {passed_students}")
    print(f"Failed Students ({len(failed_students)}): {failed_students}")
    print("-----------------------------")


# Task 6: Results Table and User Loop
def display_results_table(marks_dict, grades_dict):
    """Print formatted output table."""
    print("\n---------------------------------")
    print(f"{'Name':<15}{'Marks':<10}{'Grade':<5}")
    print("---------------------------------")
    for name in marks_dict:
        print(f"{name:<15}{marks_dict[name]:<10}{grades_dict[name]:<5}")
    print("---------------------------------")


# Main program loop
def main():
    print("===== Gradebook Management System =====")

    marks = input_student_data()

    while True:
        print("\nChoose an option:")
        print("1. Show Statistical Analysis")
        print("2. Show Grades & Distribution")
        print("3. Show Pass/Fail Report")
        print("4. Display Results Table")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            display_statistics(marks)
        elif choice == '2':
            grades = assign_grades(marks)
            grade_distribution(grades)
        elif choice == '3':
            pass_fail_list(marks)
        elif choice == '4':
            grades = assign_grades(marks)
            display_results_table(marks, grades)
        elif choice == '5':
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.")


# Run the program
if __name__ == "__main__":
    main()