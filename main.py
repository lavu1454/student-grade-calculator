def calculate_grade(average):
    if average >= 95:
        return "A+", "Exceptional Performance"
    elif average >= 90:
        return "A", "Outstanding Performance"
    elif average >= 75:
        return "B", "Very Good Performance"
    elif average >= 60:
        return "C", "Good Performance"
    elif average >= 50:
        return "D", "Satisfactory Performance"
    else:
        return "Fail", "Needs Improvement"


def main():
    print("===== Student Grade Calculator v3.0 =====")

    name = input("Enter student name: ")

    while True:
        try:
            num_subjects = int(input("Enter number of subjects: "))
            if num_subjects <= 0:
                print("Number of subjects must be greater than 0.")
                continue
            break
        except ValueError:
            print("Please enter a valid number.")

    marks = []
    max_marks = 100

    for i in range(num_subjects):
        while True:
            try:
                mark = int(input(f"Enter mark for subject {i+1} (0-100): "))
                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("Marks must be between 0 and 100.")
            except ValueError:
                print("Please enter a valid number.")

    total = sum(marks)
    average = total / num_subjects
    percentage = (total / (num_subjects * max_marks)) * 100

    highest = max(marks)
    lowest = min(marks)

    grade, description = calculate_grade(average)

    status = "PASS" if average >= 50 else "FAIL"

    if percentage >= 75:
        distinction = "Distinction"
    else:
        distinction = "No Distinction"

    print("\n===== Final Result =====")
    print("Student Name:", name)

    print("\nSubject Marks:")
    for i, mark in enumerate(marks, start=1):
        print(f"Subject {i}: {mark}")

    print("\nTotal Marks:", total)
    print("Average:", round(average, 2))
    print("Percentage:", round(percentage, 2), "%")
    print("Highest Mark:", highest)
    print("Lowest Mark:", lowest)
    print("Grade:", grade)
    print("Performance:", description)
    print("Status:", status)
    print("Category:", distinction)


if __name__ == "__main__":
    main()