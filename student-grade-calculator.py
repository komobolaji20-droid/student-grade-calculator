school_name = "Dell International College"
name = input("Enter your name: ").strip().title()
classes = input("Enter your class: ").strip().upper()
subject = "Digital Technology" 
score1 = float(input("Score 1(out of 20): "))
score2 = float(input("Score 2(out of 20): "))
score3 = float(input("Score 3(out of 60): "))

if score1 > 20 or score2 > 20 or score3 > 60:
    print("Invalid input: a score is higher than its maximum.")
else:
    ca_total = score1 + score2
    total_score = ca_total + score3

if total_score >= 70:
    grade = "A"
elif total_score >= 60:
    grade = "B"
elif total_score >= 50:
    grade = "C"
elif total_score >= 45:
    grade = "D"
elif total_score >= 40:
    grade = "E"
else:
    grade = "F"
print("=" * 30)
print("Student Result Summary")
print("=" * 30)
print(f"Student Name: {name}")
print(f"Class: {classes}")
print(f"Subject: {subject}")
print(f"School: {school_name}")
print(f"CA Total(out of 40): {ca_total:.2f}")
print(f"Exam(out of 60): {score3:.2f}")
print(f"Total score(out of 100): {total_score:.2f}")
print(f"Percentage: {total_score:.2f}%")
print(f"Grade: {grade}")
