# Student Grade Checker
# This program calculates students grades based for three courses.

print("STUDENT GRADE CHECKER")

# Get students name 
name = input("Enter your name: ")

#Get scores for the three courses 
intro_to_computing = float(input("Enter your score for Introduction to Computing: "))
Calculus_1 = float(input("Enter your score for Calculus 1: "))
Foundations_of_design_and_entreprenuership = float(input("Enter your score for Foundations of Design and Entrepreneurship: "))

#check if the scores are valid
if intro_to_computing < 0 or intro_to_computing > 100:
    print("Invalid score for Introduction to Computing. Please enter a score between 0 and 100.")
if Calculus_1 < 0 or Calculus_1 > 100:
    print("Invalid score for Calculus 1. Please enter a score between 0 and 100.")
if Foundations_of_design_and_entreprenuership < 0 or Foundations_of_design_and_entreprenuership > 100:
    print("Invalid score for Foundations of Design and Entrepreneurship. Please enter a score between 0 and 100.")
    
else:
    # Calculate the average score
    average_score = (intro_to_computing + Calculus_1 + Foundations_of_design_and_entreprenuership) / 3

    # Determine the grade based on the average score
    if average_score >= 90:
        grade = "A"
    elif average_score >= 80:
        grade = "B"
    elif average_score >= 70:
        grade = "C"
    elif average_score >= 60:
        grade = "D"
    else:
        grade = "F"

    # Print the results
    print(f"\n{name}, your average score is: {average_score:.2f}")
    print(f"Your final grade is: {grade}")
    
    if average_score >= 60:
        print("Congratulations! You have passed the courses.")
    else:
        print("Unfortunately, you have failed the courses. Better luck next time!")