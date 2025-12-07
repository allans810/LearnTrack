# 🎓 LearnTrack  
*A simple, Python-based analytics system that helps track student performance, identify top performers, and detect students at risk.*

---

## 📌 Project Overview  
LearnTrack is a lightweight analytics system built using Python and Pandas.  
It simulates how EdTech platforms analyze student test performance using basic data cleaning, aggregation, and report generation.

The system:

- Loads and validates raw student performance data  
- Cleans inconsistencies (missing dates, invalid scores, duplicates, etc.)  
- Computes analytics such as:  
  - Student average score & grade  
  - Course-level performance  
  - Top performers  
  - Students at risk  
- Displays results via a simple terminal menu  

LearnTrack is built entirely in Python with no external dependencies except Pandas.

---

## 🗂 Project Structure

```
LearnTrack/
│
├── Code/
│   ├── learntrack.py        # Main application (menu system)
│   └── Modules/
│       ├── analytics.py     # Analytics engine
│       ├── __init__.py      # Package initializer
│
├── Data/
│   ├── students_cleaned.csv
│   └── marks_cleaned.csv
│
└── README.md
```

---

## ✔ Features

### 🔹 1. Student-Level Analytics
- Total score  
- Total max score  
- Percentage  
- Grade (A–F)  

### 🔹 2. Course-Level Analytics
- Average score per course  
- Difficulty insights  
- Number of tests per course  

### 🔹 3. Performance Insights
- Top performers  
- Students at risk (< 40%)  
- Hardest/easiest tests  

### 🔹 4. Menu-driven CLI
Use the terminal to select options such as:

```
1. Student averages
2. Course averages
3. Top performers
4. Students at risk
5. Exit
```

---

## 🔧 Technologies Used

| Component | Technology |
|----------|------------|
| Data Cleaning | Pandas |
| Analytics Logic | Python (Custom functions) |
| User Interface | Terminal-based menu |
| Data Format | CSV |

---

## 📊 How the Analytics Works

### Student Averages
```
percentage = (total_score / total_max_score) * 100
```

### Grades
| Grade | Rule |
|-------|--------|
| A | ≥ 85% |
| B | ≥ 70% |
| C | ≥ 55% |
| D | ≥ 40% |
| F | < 40% |

### Top Performers
Returns best 20 students by percentage.

### At-Risk Students
Percentage < 40%

---

## 🧹 Data Cleaning Summary

The cleaned datasets remove:

- Invalid scores (score > max_score)  
- Missing or invalid dates  
- Duplicate test attempts  
- Inconsistent course names  
- Marks for non-existent students  

Final dataset contains:

- **5,000 students**  
- **~32,000 validated mark records**

---

## 📥 Sample Output

### Student Summary
```
   student_id  total_score  total_max  total_tests  percentage grade
0           1          234        300            4        78.0     C
1           2          190        250            3        76.0     C
```

### Course Summary
```
        course  total_score  total_max  total_tests  percentage
0  Python Basics        15420      20000         800       77.1
```

