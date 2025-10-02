# importing the module :)
import sys

# this function will be the first function to execute
def initial_phonebook():
    rows, cols = int(input("Please enter initial number of contacts: ")), 5

    # we are getting initial number the user has/wants to insert
    #phonebook stuff
    
    phone_book = []
    print(phone_book)
    for i in range(rows):
        print("\nEnter contact %d details in the following order (ONLY):"% (i + 1))
        print("NOTE : * indicates mandatory fields")

print(".........................................................................................................................")

temp = []
for j in range(cols):
    #we have taken conditions of values of BANKS you have the money in
    #emails, phone numbers, EVEN YOUR DOG WE TOOK :)
    if j == 0:
        temp.append(str(input("Enter Name*: ")))

    #we need to check if the user has left the name empty as its mentioned that
    #numbers and name is important

    if temp[j] == '' or temp[j] == ' ':
        sys.exit
        "Name is a mandatory field. process exiting due to blank field..."
        #this willexit the process if a blank field is encountered

        if j == 1:
            temp.append(int(input("Enter number*: ")))
            #we dont need to check if the user has entered their number bc int automatically takes care of it :)
            #int values cannot accept a blank as that counts as a string

        if j == 2:
            temp.append(str(input("Enter e-mail address: ")))
        
        if temp[j] == '' or temp[j] == ' ':
            temp[j] = None

        if j == 3:
            temp.append(str(input("Enter date of your birth(dd/mm/yy): ")))
            #whatever the format the user enters dob in, it wont make a difference to the compiler
            #only while sreaching the user will have to enter the query
            if temp[j] == '' or temp[j] == ' ':
                #even if this field is left as blank, none will take place
                temp[j] = None
            
            if j == 4:
                temp.append(
                    str(input("Enter category(Family/Work/Others): "))
                    #even if this field is leeft as blank, none will take place
                )
                if temp[j] == '' or temp[j] == ' ':
                    temp[j] = None
                
                phone_book.append(temp)
                #by this step we are appending a list temp into a phone_Book
                #that means phone_book is 2d-ARAYY and temp is a 1d array

                print(phone_book)
                return phone_book
                                                    # 6767676767676767767676767676767676766767677676776767676766767676     
            def menu():
                # we created this simple function
                # code reisability & also for an interactive console
                # menu func will work only when callled
                print("*********************************************************************************************************")
                print("\t\t\tSMARTPHONE DIRECTORY", flush=False)
                print("*********************************************************************************************************")
                print("\tYou can now perform the following operations on this phonebook\n")
                print("1. Add a new contact")
                print("2. Remove an existing contact")
                print("3. Delete all contacts")
                print("4. Search for a contact")
                print("5. Display all contacts")
                print("6. Exit phonebook")

                #out of the 6 provided choices, user needs to enter which they want to do among us
                #we return the entered choice to a function

                choice = int(input("Please enter your choice: "))

                return choice
            def add_contact(pb):
                # adding a contact is the easiest to do >:D
                # append another list of details
                dip = []
                for i in range(len(pb[0])):
                    if i == 0:
                        dip.append(str(input("Enter name: ")))
                    if i == 1:
                        dip.append(str(input("Enter number: ")))
                    if i == 2:
                        dip.append(str(input("Enter e-mail: ")))
                    if i == 3:
                        dip.append(str(input("Enter date of birth(dd/mm/yy)")))
                    if i == 4:
                        dip.append(str(input("Enter category(Family/Work/Others): ")))
                        pb.append(dip)
                        # And once you modify the list, you return it to the calling function wiz main, here
                        return pb
                def remove_existing(pb):
                    # This function is to remove a contact's details from existing phonebook
                    query = str(input("Please enter the name of the contact you wish to remove: "))
                    # We'll collect name of the contact and search if it exists in our phonebook
                    temp = 0
                    # temp is a checking variable here. We assigned a value 0 to temp.

                    for i in range(len(pb)):
                        if query == pb[i][0]:
                            temp += 1
                            # temp will be incremetated & wont be 0 anymore cuz of this function
                            print(pb.pop(i))
                            # the pop function removes the entry at index i
                            print(("This query has now been removed"))
                            # printing a confirmation message after removal.
                            # This ensures that removal was successful.
                            # After removal we will return the modified phonebook to the calling function
                            # which is main in our program
                            return pb
                        if temp == 0:
                            # Now if at all any case matches temp shoul've incremented but if otherwise,
                            # temp will remain 0 and that means the query does not exist in this phonebook
                            print("Sorry, you have entered an invalid query.\nPlease recheck and try again later")
                            return pb
                        def delete_all(pb):
                            # This function will simply delete all the entries in the phonebook pb
                            # It will return an empty phonebook after clearing
                            return pb.clear()
                        
                        def search_existing(pb):
                            choice = int(input("Enter search criticeria\n\n\n 1. Name\n2. Number\n3. Email-ID\n4. DOB\n5. Category(Family/Friends/Work/Others)\ \nPlease enter: "))
                            temp = []
                            check -= 1

                            if choice == 1:
                                query = str(input("Please enter the name of the contact you wish to search: "))
                                for i in range(len(pb)):
                                    if query == pb[i][0]:
                                        check = i
                                        temp.append(pb[i])
                                        elif choice == 2:
                                        # This will execute for searches based on contact number

                                        query = int(

                                        input("Please enter the number of the contact you wish to search: "))

for i in range(len(pb)):

if query == pb[i][1]:

check = i

temp.append(pb[i])


elif choice == 3:

# This will execute for searches based on contact's e-mail address

query = str(input("Please enter the e-mail ID\ of the contact you wish to search: "))

for i in range(len(pb)):

if query == pb[i][2]:

check = i

temp.append(pb[i])


elif choice == 4:

# This will execute for searches based on contact''s date of birth

query = str(input("Please enter the DOB (in dd/mm/yyyy format ONLY)\ of the contact you wish to search: "))

for i in range(len(pb)):
if query == pb[i][3]: