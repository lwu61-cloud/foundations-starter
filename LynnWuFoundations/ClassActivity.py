# Class Activity
# Topics: Nested Loops and Lists
"""
This activity uses a beverage menu generator to help students understand the execution order of nested loops and the list sort function.
Instructors should guide students to understand the following code, then answer:
(1) How many combinations can the generator create in this example?
(2) Why the two print methods give different outputs?
"""

def main():
    # show a menu of raw beverage materials
    list1 = ["ice", "sugar", "honey"]
    list2 = ["apple", "strawberry", "blueberry"]
    list3 = ["milk", "yogurt", "tea"]
    
    new_menu = []
    # for each list, take 1 item
    # combine the 3 items in the following order: (item from list 1, 2, 3)
    for item1 in list1:
        for item2 in list2:
            for item3 in list3:
                combination = item1 + " " + item2 + " " + item3
                # store the items in a new list
                new_menu.append(combination)
    
    # sort the new list in alphabetical order
    # print the list
    # Instructor should use # to control which method to execute
    # method 1: print(newmenu.sort)
    #print(new_menu.sort()) 
    # method 2:newlist.sort
    #  print(newlist)
    new_menu.sort()
    print(new_menu)
   

if __name__ == "__main__":
    main()