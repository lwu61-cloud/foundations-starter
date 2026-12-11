# Homework_Assignment starter code
# Topics: Nested Loops and Lists
"""
This is the homework assignment on Nested Loops and List.
Students are required to complete the following codes of score analyzer.
"""
# Initialize student scores:
student1 = [24,68,75]
student2 = [76,49,53]
student3 = [85,29,60]
class_scores =[student1, student2,student3]

def show_menu():
    """This function shows a menu to ask what parts does user want to call on"""
    print("1: change one score value")
    print("2: add one new score value")
    print("3: add a new student list")
    print("4: calculate average value of each student")
    print("5: convert the class_score list to a 2-D score table")
    print("6: break the program")
    user_input = input("Please select from the functions (1/2/3/4/5/6): ")
    return user_input
    # show a menu to ask what parts does user want to call on
    # (1/2/3/4/5/6)
    # 1: change one score value
    # 2: add one new score value
    # 3: add a new student list
    # 4: calculate average value of each student
    # 5: convert the class_score list to a 2-D score table
    # 6: break the program
    
    
def change_score(student_position,score_position, changed_score):
    """This function using indexes to change a specific score value in class_score list."""
    # access to the score value using index position
    # change the specific score value
    # print the new list
    class_scores[student_position][score_position] = changed_score
    print(class_scores)

def add_a_new_score(student_list,score_position, add_score):
    """This function adds a new score to a certain index in class_score list."""
    # access to the score value using index position
    # use list insert function to add 1 score for an existed student
    student_list.insert(score_position, add_score)
    print(class_scores)

def add_a_new_student(newstudent_list):
    """This function takes a new student's score list and add it into class_score."""
    # use list append function to add scores of a new student
    class_scores.append(newstudent_list)
    print(class_scores)
    
def average_student_score(student_list):
    """This function takes one student's score list and calculate its average value."""
    # add all student scores together
    # divided by the number of scores
    # return the average score
    sum = 0
    for i in student_list:
        sum += i
    num = len(student_list)
    avg = sum/num
    return avg
    
def convert_to_table(class_scores):  # see the expected output screenshot in the README file
    """This function takes the class_score and convert it into a table."""
    print("Student\tQuiz1\tQuiz2\tQuiz3")
    # take each list of student score as a row
    # for i in :
    for i in range(len(class_scores)):
        # print
        print(f"Student{i+1}",end=" ")
        # take each quiz score as a column
        # for j in :
        for j in range(len(class_scores[i])):
            # print
            print(class_scores[i][j],end="\t")
        print()
    
    
def main():
    # recycle the following steps until the loop breaks
    while True:
        # show the menu
        user_choice = show_menu()
        # if 1:
        if user_choice == "1":
            # change a specific score in the student_scores list
            change_score(1,0,13)
        # if 2:
        if user_choice == "2":
            # add a new score in one student's score list
            add_a_new_score(student1,1,13)
        # if 3:
        if user_choice == "3":
            # add a new student's score list
            add_a_new_student([35,72,68])
        # if 4:
        if user_choice == "4":
            # calculate the average of each student's score list
            st1_average = average_student_score(student1)
            st2_average = average_student_score(student2)
            st3_average = average_student_score(student3)
            # print the avg value
            print(st1_average, st2_average, st3_average)
            
        # if 5:
        if user_choice == "5":
            # turn the student_scores list into a table using conver_to_table function
            convert_to_table(class_scores)
            # print the new table
        
        # if 6:
        # break the program
        if user_choice == "6":
            break
            
    
if __name__ == "__main__":
    main()



