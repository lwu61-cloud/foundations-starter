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
student_scores =[student1, student2,student3]

def show_menu():
    # show a menu to ask what parts does user want to call on
    # (1/2/3/4/5/6)
    # 1: change a score value in a list
    # 2: add one new score value
    # 3: add a new student list
    # 4: calculate average value of a student
    # 5: convert the score lists to a 2-D score table
    # 6: break
    PASS
    
    
def change_score(student_position,score_position, changed_score):
    # access to the score value using index position
    # change the specific score value
    # print the new list
    PASS

def add_a_new_score(student_list,score_position, add_score):
    # access to the score value using index position
    # use list insert function to add 1 score for an existed student
    PASS
    
def add_a_new_student(newstudent):
    # access to the score value using index position
    # use list append function to add scores of a new student
    PASS
    
def average_student_score(student_list):
    # access the list of student score that needed to be calculate
    # add all student scores together
    # divided by the number of scores
    # return the average score
    PASS

def convert_to_table(student_scores):
    # complete the following loop to convert student_scores into a table
    print("student\tQuiz1\tQuiz2\tQuiz3 ")
    # take each list of student score as a row
    # for i in :
        # print()
        
        # take each quiz score as a column
        # for j in :
            # print()
    PASS
    
    

def main():
    # recycle the following steps until the loop breaks
    while True:
        # show the menu
        user_choice = show_menu()
        # if 1:
            # change a specific score in the student_scores list
            # print the new list
        # if 2:
            # add a new score in one student's score list
            # print the new student_scores list
        # if 3:
            # add a new student's score list
            # print the new student_scores list
        # if 4:
            # calculate the average of a student's score list
            # print the avg value
            
        # if 5:
            # turn the student_scores list into a table using conver_to_table function
            # print the new table
        
        # if 6:
        # break the program
            break
    
    
if __name__ == "__main__":
    main()

