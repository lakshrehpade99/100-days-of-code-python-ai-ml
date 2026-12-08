# Day 09: Conditional Statements

score = float(input("Enter marks out of 100: "))

if not 0 <= score <= 100:  #Checks if input score is between 0 and 100 
    print("Marks must be between 0 and 100.")
elif score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
elif score >= 60:
    print("Grade: D")
else:
    print("Grade: Needs improvement")