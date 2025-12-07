import pandas as pd
from Modules import analytics

def main():
    # Load cleaned data
    students = pd.read_csv(r"C:\Users\adrac\Downloads\Data Analytics\Projects\LearnTrack\Data\students_cleaned.csv")
    marks = pd.read_csv(r"C:\Users\adrac\Downloads\Data Analytics\Projects\LearnTrack\Data\marks_cleaned.csv")

    while True:
        print("\n=== LearnTrack Menu ===")
        print("1. Student averages")
        print("2. Course averages")
        print("3. Top performers")
        print("4. Students at risk")
        print("5. Exit")

        choice = input("Enter your choice: ")


        # 1. STUDENT AVERAGES

        if choice == "1":
            student_avg = analytics.calculate_student_average(marks)
            student_avg = analytics.assign_grades(student_avg)
            print(student_avg.head(10))


        # 2. COURSE AVERAGES

        elif choice == "2":
            course_avg = analytics.calculate_course_average(marks)
            print(course_avg)


        # 3. TOP PERFORMERS

        elif choice == "3":
            student_avg = analytics.calculate_student_average(marks)
            student_avg = analytics.assign_grades(student_avg)
            top = analytics.get_top_performers(student_avg)
            print(top)


        # 4. AT-RISK STUDENTS

        elif choice == "4":
            student_avg = analytics.calculate_student_average(marks)
            student_avg = analytics.assign_grades(student_avg)
            risk = analytics.get_students_at_risk(student_avg)
            print(risk)


        # 5. EXIT

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
