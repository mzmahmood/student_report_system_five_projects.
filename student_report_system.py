def student_report_system():
    # -----------------------------
    # Project 1: Data Types – Student Info
    # -----------------------------
    is_student = input("Are you a student? (yes/no): ").strip().lower() == "yes"
    name = input("Enter your name: ")
    age = int(input("Enter your age: "))
    height = float(input("Enter your height (in cm): "))
    
    # -----------------------------
    # Project 2: Lists – Subjects
    # -----------------------------
    subjects = ['Math', 'Urdu', 'English', 'Physics', 'Chemistry', 'Biology', 'Pak Studies']
    print("\nCurrent subjects:", ", ".join(subjects))
    
    rem = input('\nWhich subject do you want to remove: ').strip().title()
    if rem in subjects: subjects.remove(rem)
    add = input('Which subject do you want to add: ').strip().title()
    if add and add not in subjects: subjects.append(add)
    
    # -----------------------------
    # Project 3: Dictionaries – Student Record (marks)
    # -----------------------------
    marks, total = {}, 0
    for sub in subjects:
        score = int(input(f"Enter marks for {sub} (out of 100): "))
        marks[sub], total = score, total + score
    
    # -----------------------------
    # Project 4: If/Else – Pass/Fail
    # -----------------------------
    max_marks = len(subjects) * 100
    percentage = total / max_marks * 100
    result = "PASSED" if percentage >= 50 else "FAILED"
    
    # -----------------------------
    # Project 5: Loops – Report Card
    # -----------------------------
    print("\n📘 FINAL STUDENT REPORT")
    print("=" * 40)
    print(f"STUDENT STATUS : {'Yes' if is_student else 'No'}")
    print(f"NAME           : {name}")
    print(f"AGE            : {age}")
    print(f"HEIGHT (cm)    : {height}")
    
    print("\nSUBJECTS & MARKS:")
    for s, m in marks.items():
        print(f"{s:<15}: {m}/100")
    
    print("-" * 40)
    print(f"TOTAL OBTAINED : {total}/{max_marks}")
    print(f"PERCENTAGE     : {percentage:.2f}%")
    print(f"RESULT         : {result}")
    print("=" * 40)
    
student_report_system()
