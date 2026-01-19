import json

# STEP 3: Load students data when program starts
try :
    with open("students.json","r") as file :
        students = json.load(file)
except FileNotFoundError :
    students = {}

#  Here are the list of choices
print("1. Add student")
print("2. View all students")
print("3. Show total & average")
print("4. Update students")
print("5. Delete students")
print("6. Exit")

print("Enter your choice (1-6):")
while True :
    # Take input with error handling
    try :
        choice = int(input("Please enter the choice number: "))
    except ValueError :
        print("Invalid choice! Please enter a number between 1 and 6.")
        continue

    # Validate choice i.e number do exceed from 1 to 6
    if choice > 6 or choice < 1 :
        print("Invalid choice! Please enter a number between 1 and 6.")
        continue
       
    # add the students
    if choice == 1 :
        name = input("Please enter the students name: ")
        students[name] = {}
        students[name]['roll number'] = int(input("Please enter the roll number of student: "))
        students[name]['marks'] = []
        total_sub_num = int(input("Please enter the number of subject you want to enter: "))
        for i in range(total_sub_num) :
            subject_marks = int(input("Please enter the marks of student: "))
            students[name]['marks'].append(subject_marks)

    # view all students
    elif choice == 2 :
        for keys,values in students.items() :
            print(keys,"|","roll:",values['roll number'],"|","marks:",values['marks'])
    
    # Show Total & Average Marks
    elif choice == 3 :
        for keys,values in students.items() :
            total_marks = 0
            average = 0
            for i in values['marks'] :
                total_marks += i
                average = round(total_marks / len(values['marks']), 2)
            if average >= 90:
                grade = "A+"
            elif average >= 80:
                grade = "A"
            elif average >= 70:
                grade = "B"
            elif average >= 60:
                grade = "C"
            else:
                grade = "F"
            students[keys]['grade'] = grade

            print(keys,"| Total :",total_marks,"| average :",average,"| grade :",grade )
    
    # update the students
    elif choice == 4 :  
        print("Which student do you want to update?")
        name = input("Please enter the students name: ")
        if name in students :
            print("1. Update name")
            print("2. Update roll number")
            print("3. Update marks")
            print("4. Back")
            print("Enter your update choice (1-4):")
            while True :
                # Take input with error handling
                try :
                    update_choice = int(input("Please enter the update choice number: "))
                except ValueError :
                    print("Invalid choice! Please enter a number between 1 and 4.")
                    continue

                # Validate choice i.e number do exceed from 1 to 4
                if update_choice > 4 or update_choice < 1 :
                    print("Invalid update choice! Please enter a number between 1 and 4.")
                    continue
                if update_choice == 1 :
                    while True :
                        name_update = input("Please update the students name : ")
                        if name_update not in students :
                            break
                    students[name_update] = students[name].copy()
                    del students[name]
                
                elif update_choice == 2 :
                    students[name]['roll number'] = int(input("Please update the roll number of student: "))

                elif update_choice == 3 :
                    print("Here are the choices for you to make update in the marks.")
                    print("1.Replace all marks")
                    print("2.Add new marks")
                    print("3.Modify a certain mark")
                    print("4.Go back")
                    print("Enter your choice (1-4):")
                    while True :
                        # Take input with error handling
                        try :
                            update_marks_choice = int(input("Please enter the update marks choice number: "))
                        except ValueError :
                            print("Invalid choice! Please enter a number between 1 and 4.")
                            continue

                        # Validate choice i.e number do exceed from 1 to 4
                        if update_marks_choice > 4 or update_marks_choice < 1 :
                            print("Invalid update choice! Please enter a number between 1 and 4.")
                            continue
                                               
                        current_marks = students[name]['marks']

                        if update_marks_choice == 1 :
                            print("Here is the current marks of the", name,": ")
                            print(current_marks)
                            total_sub_num = int(input("Please enter the number of subject you want to enter: "))
                            students[name]['marks'] = []
                            for i in range(total_sub_num) :
                                subject_marks = int(input("Please enter the marks of student: "))
                                students[name]['marks'].append(subject_marks)
                            print("Updated marks of", name, ":", students[name]['marks'])

                        elif update_marks_choice == 2 :
                            print("Here is the current marks of the", name,": ")
                            print(current_marks)
                            total_new_sub_num = int(input("Please enter the number of new subject you want to enter: "))
                            for i in range(total_new_sub_num) :
                                subject_marks = int(input("Please enter the marks of student: "))
                                students[name]['marks'].append(subject_marks)
                            print("Updated marks of", name, ":", students[name]['marks'])

                        elif update_marks_choice == 3 :
                            print("Here is the current marks of the", name,": ")
                            print(current_marks)
                            while True :
                                user_input = int(input("Please input the index number of the mark you want to change (starting from 1): "))
                                while user_input < 1 or user_input > len(students[name]['marks']):
                                    user_input = int(input("Please input a valid index (1 to length): "))

                                # Convert 1-based input to 0-based index
                                index = user_input - 1
                                students[name]['marks'][index] = int(input("Please input the the new mark: "))
                                print("Updated marks of", name, ":", students[name]['marks'])

                                # In case you want to modify 2 or more 
                                while True :
                                    print("Do you want to modify another mark? Yes or No")
                                    answer = input("yes or no? ").lower()
                                    if answer == 'yes' or answer == 'no':
                                        break  # exit this small validation loop
                                    else :
                                        print("Invalid input! Please type yes or no.")
                                if answer == 'yes' :
                                        continue 
                                if answer == 'no' :
                                        break

                        elif update_marks_choice == 4 :
                            print("Going back to the menu...........")
                            break
                            
                elif update_choice == 4 :
                    print("Going back to the menu...........")
                    break

    elif choice == 5 :
        print("Which student do you want to delete?")
        name = input("Please enter the students name: ")
        if name in students :
            del students[name]
            print(students)


    # Check if the students dictionary is empty
    if not students:
        print("No students added yet!")
        continue  # go back to menu

        # Exit the program
    elif choice == 6 :
        with open("students.json","w") as file :
            json.dump(students,file)
        print("Data saved.Exiting the program...........")
        break


