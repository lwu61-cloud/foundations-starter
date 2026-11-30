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
    print("1: change a specific score value \n2: append a score value \n3: calculate the average score for a specific student \n4: convert the list to a table")
    user_input = input("Please select from the functions (1/2/3/4/5/6): ")
    return user_input
    # show a menu to ask what parts does user want to call on
    # (1/2/3/4)
    # 1: change a score value in a list
    # 2: add one new score value
    # 3: add a new student list
    # 4: calculate average value of each student
    # 5: convert the score lists to a 2-D score table
    # 6: break the program
    
    
def change_score(student_position,score_position, changed_score):
    student_scores[student_position][score_position] = changed_score
    print(student_scores)
    # access to the score value using index position
    # change the specific score value
    # print the new list

def add_a_new_score(student_list,score_position, add_score):
    student_list.insert(score_position, add_score)
    print(student_scores)
    # access to the score value using index position
    # use list insert function to add 1 score for an existed student

def add_a_new_student(newstudent):
    student_scores.append(newstudent)
    print(student_scores)
    # access to the score value using index position
    # use list append function to add scores of a new student
    
def remove_score(remove_value):
    student_scores.remove(remove_value)
    # access to the score value using index position
    # use list function to delete score
    PASS
    
def average_student_score(student_list):
    sum = 0
    for i in student_list:
        sum += i
    num = len(student_list)
    avg = sum/num
    return avg
    # access the list of student score that needed to be calculate
    # add all student scores together
    # divided by the number of scores
    # return the average score

def convert_to_table(student_scores):  # see the expected output screenshot in the README file instructions
    print("Student\tQuiz1\tQuiz2\tQuiz3 ")
    for i in range(len(student_scores)):
        print(f"Student{i+1}",end=" ")
        for j in range(len(student_scores[i])):
            print(student_scores[i][j],end="\t")
        print()
    # take each list of student score as a row
    # take each quiz score as a column
    
    
def main():
    # recycle the following steps until the loop breaks
    while True:
        # show the menu
        user_choice = show_menu()
        # if 1:
        if user_choice == "1":
            a = 1
            b = 0
            c = 13
            # change a specific score in the student_scores list
            change_score(a,b,c)
            # print the new list
        # if 2:
        if user_choice == "2":
            add_a_new_score(student1,1,13)
            # add a new score in one student's score list
            # print the new student_scores list
        # if 3:
        if user_choice == "3":
            add_a_new_student([35,72,68])
            # add a new student's score list
            # print the new student_scores list
        # if 4:
        if user_choice == "4":
            st2_average = average_student_score(student2)
            print(st2_average)
            # calculate the average of a student's score list
            # print the avg value
            
        # if 5:
        if user_choice == "5":
            convert_to_table(student_scores)
            # turn the student_scores list into a table using conver_to_table function
            # print the new table
        
        # if 6:
        # break the program
        if user_choice == "6":
            break
            
    
if __name__ == "__main__":
    main()
