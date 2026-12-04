students = (
    ("S001", "Ava", 85, 92, 78),
    ("S002", "Ben", 92, 88, 95),
    ("S003", "Chloe", 66, 75, 70),
    ("S004", "Daniel", 95, 91, 94),
    ("S005", "Emma", 78, 85, 82),
    ("S006", "Finn", 90, 96, 93),
    ("S007", "Grace", 72, 68, 80),
    ("S008", "Henry", 88, 79, 85),
    ("S009", "Isla", 94, 89, 92),
    ("S010", "Jack", 81, 77, 74),
)

# 1. Every student: total and average
print("ID\tName\tMath\tScience\tEnglish\tTotal\tAverage")
for s in students:
    student_id, name, math, science, english = s
    total = math + science + english
    avg = total / 3
    print(f"{student_id}\t{name}\t{math}\t{science}\t{english}\t{total}\t{avg:.1f}")
print()

# 2. Every subject: lowest, highest, average
math_scores = [s[2] for s in students]
science_scores = [s[3] for s in students]
english_scores = [s[4] for s in students]
print(f"Math: low {min(math_scores)}, high {max(math_scores)}, average {sum(math_scores) / len(math_scores)}")
print(f"Science: low {min(science_scores)}, high {max(science_scores)}, average {sum(science_scores) / len(science_scores)}")
print(f"English: low {min(english_scores)}, high {max(english_scores)}, average {sum(english_scores) / len(english_scores)}")
print()

# 3. Top students: average above 90
print("Top students (average above 90):")
for s in students:
    student_id, name, math, science, english = s
    avg = (math + science + english) / 3
    if avg > 90:
        print(f"{student_id}\t{name}\t{avg:.1f}")

# Output:
# ID	Name	Math	Science	English	Total	Average
# S001	Ava	85	92	78	255	85.0
# S002	Ben	92	88	95	275	91.7
# S003	Chloe	66	75	70	211	70.3
# S004	Daniel	95	91	94	280	93.3
# S005	Emma	78	85	82	245	81.7
# S006	Finn	90	96	93	279	93.0
# S007	Grace	72	68	80	220	73.3
# S008	Henry	88	79	85	252	84.0
# S009	Isla	94	89	92	275	91.7
# S010	Jack	81	77	74	232	77.3
#
# Math: low 66, high 95, average 84.1
# Science: low 68, high 96, average 84.0
# English: low 70, high 95, average 84.3
#
# Top students (average above 90):
# S002	Ben	91.7
# S004	Daniel	93.3
# S006	Finn	93.0
# S009	Isla	91.7
