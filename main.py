from input_handler import get_marks
from grade_calculator import calculate_grade

def main():
    marks = get_marks()

    if marks is not None:
        grade = calculate_grade(marks)
        print(f"Your grade is: {grade}")

if __name__ == "__main__":
    main()
