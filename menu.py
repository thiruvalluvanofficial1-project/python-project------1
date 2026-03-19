"""
creating menu :
            1) add
            2) remove
            3) edit or update
            4) view
            5) exit
            """

from features import (add_employee, delete_employee, update_employee_single_field, view_employee, )

def project_menu(access):
    while True:
        print("----employee management menu----")
        print("1. add employee")
        print("2. view employees")
        print("3. update employee")
        print("4. delete employee")
        print("5. exit")

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("enter a valid choice ---------")
            continue

        if choice == 1:
            add_employee(access)

        elif choice == 2:
            view_employee(access)

        elif choice == 3:
            update_employee_single_field(access)

        elif choice == 4:
            delete_employee(access)

        elif choice == 5:
            print("exiting from program ")
            access.close()
            break

        else:
            print("enter a valid choice")
            continue




