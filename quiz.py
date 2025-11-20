import random

print("Hello!")
print("Welcome to my math quiz!")
print("This program will test your knowledge of multiplication through ten questions.")
print("These will all be easy, so no calculators, pens, pencils, or paper.")
print("Good luck!")
number_of_correct_answers = 0
for question in range(10):
    x = random.randint(-12, 12)
    y = random.randint(-12, 12)
    try:
        user_answer = float(input(f"What is {x} times {y}? "))
    except ValueError:
        print("Only numbers please, try again")
    else:
        real_answer = x * y
        if user_answer == real_answer:
            print("Correct")
            number_of_correct_answers = number_of_correct_answers + 1
        else:
            print("Wrong")

percentage = number_of_correct_answers/10 * 100
print(f"You got {number_of_correct_answers} out of 10 questions right.")
print("You're percentage is ", percentage)