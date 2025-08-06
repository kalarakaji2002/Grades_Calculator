def get_marks():
    try:
        user_input = input("Enter your marks (0 - 100): ")
        marks = int(user_input)

        if 0 <= marks <= 100:
            return marks
        else:
            print("Marks must be between 0 and 100.")
            return None

    except ValueError:
        print("Invalid input. Please enter a number.")
        return None
