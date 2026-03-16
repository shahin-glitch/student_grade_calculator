# let us write funtion to calculate grade
def calculate_grade(average):
    
# Condition statements    
    if average>= 90:
        return "A"
    elif average>=80:
        return "B+"
    elif average>=70:
        return "B"
    elif average>=50:
        return "C+"
    elif average>=40:
        return "C"
    else:
        return "Fail"
    
# Main function starts from here    
def main():
    
# initializing total = 0    
    total = 0
    subjects = int(input("Enter number of subjects: "))

# for loop    
    for i in range(subjects):
        marks = float(input(f"Enter marks of subject {i+1}: "))
        
        total += marks
        average = total/subjects
        grade = calculate_grade(average)
 
 
# Ouputs        
        print("\nAverage Marks: ",average)
        print("Grade: ",grade)
# Running the program        


main()        