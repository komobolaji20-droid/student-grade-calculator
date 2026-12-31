# Student Grade Calculator

A small Python program that collects a student's scores and prints a clear result summary with a percentage and a grade.

## What it does

1. Asks for the student's name and class.
2. Asks for two continuous assessment scores, each out of 20.
3. Asks for one exam score out of 60.
4. Cleans the name and class with method chaining.
5. Rejects any score that is higher than its maximum.
6. Calculates the CA total, the overall total and the percentage.
7. Chooses a grade and prints a formatted summary.

## How to run it

You need Python 3 installed. In a terminal, go to the project folder and run:

```
python3 student_grade_calculator.py
```

## Sample run

All names and scores below are made up for demonstration.

```
Enter your name: miracle sunday esther
Enter your class: ss3
Score 1 (out of 20): 14
Score 2 (out of 20): 16
Score 3 (out of 60): 52
```

Output:

```
================================
Student Result Summary
================================
Student Name: Miracle Sunday Esther
Class: SS3
CA Total (out of 40): 30.00
Exam (out of 60): 52.00
Total score (out of 100): 82.00
Percentage: 82.00%
Grade: A
```

## Grade bands

| Total score | Grade |
| --- | --- |
| 70 and above | A |
| 60 to 69 | B |
| 50 to 59 | C |
| 45 to 49 | D |
| 40 to 44 | E |
| Below 40 | F |

## Python concepts used

1. input() to collect answers from the user
2. float() to convert text into decimal numbers
3. strip(), title() and upper() chained to clean text
4. if, elif and else to choose a grade
5. f strings with two decimal places for formatted output

## What I learned

1. An average is only meaningful when every score uses the same scale, so a percentage out of 100 was the right answer.
2. title() lowercases every letter after the first, so upper() is better for a class name like SS3.
3. A program can run without errors and still give a wrong answer, so always check the output against a hand calculation.

## Next steps

1. Handle many students in one run.
2. Save results to a file.
3. Handle a user who types a word instead of a number.

## Author

Omobolaji Kehinde Zachariah, a teacher turned analyst learning software engineering in public.
