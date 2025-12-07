import pandas as pd




# 1. STUDENT AVERAGE CALCULATION

def calculate_student_average(marks):
    student_group = marks.groupby("student_id").agg(
        total_score = ("score", "sum"),
        total_max = ("max_score", "sum"),
        total_tests = ("test_name", "count")
    )

    student_group["percentage"] = (student_group["total_score"] / student_group["total_max"]) * 100
    student_group = student_group.reset_index()
    return student_group


# 2. GRADE ASSIGNMENT

def assign_grades(student_df):
    def grade(p):
        if p >= 85: return "A"
        elif p >= 70: return "B"
        elif p >= 55: return "C"
        elif p >= 40: return "D"
        else: return "F"

    student_df["grade"] = student_df["percentage"].apply(grade)
    return student_df


# 3. COURSE AVERAGE CALCULATION

def calculate_course_average(marks):
    course_group = marks.groupby("course").agg(
        total_score = ("score", "sum"),
        total_max = ("max_score", "sum"),
        total_tests = ("test_name", "count")
    )

    course_group["percentage"] = (course_group["total_score"] / course_group["total_max"]) * 100
    course_group = course_group.reset_index()
    return course_group


# 4. TOP PERFORMERS

def get_top_performers(student_df, top_n=20):
    # sort by percentage descending
    return student_df.sort_values(by="percentage", ascending=False).head(top_n)


# 5. STUDENTS AT RISK

def get_students_at_risk(student_df):
    return student_df[student_df["percentage"] < 40]


# 6. TEST DIFFICULTY ANALYSIS

def get_test_difficulty(marks):
    test_group = marks.groupby("test_name").agg(
        avg_score = ("score", "mean"),
        avg_percentage = (lambda x: (marks.loc[x.index, "score"] / marks.loc[x.index, "max_score"]).mean() * 100),
        attempts = ("student_id", "count")
    )
    return test_group.reset_index()
