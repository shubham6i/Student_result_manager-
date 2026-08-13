student = {}

while True:
    print("1. ADD STUDENT")
    print("2. VIEW STUDENT")
    print("3. CHECK STUDENT")
    print("4. EXIT")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        name = input("Enter the name of Student: ")
        marks = int(input("Enter the marks: "))

        student[name] = marks

        print(f"{name} successfully Added!")

    elif choice == "2":

        if not student:
            print("No Student Found")

        else:
            for name in student:
                print(name, ":", student[name])

    elif choice == "3":

        name = input("Enter Student name: ")

        if name in student:
            marks = student[name]

            if marks > 55:
                print("Pass")
            else:
                print("Fail")

        else:
            print("Student Not Found")

    elif choice == "4":
        print("Exiting......")
        break

    else:
        print("Invalid Input")