from model import structure

#=================================================___notes___===========================================================
"""
creating features :
            1) add
            2) remove
            3) edit or update
            4) view
"""
#==============================================___add_employee___=======================================================
def add_employee(access):
    print(" enter employee details : ")
    employee_name = input("employee_name : ")
    employee_email = input("employee_email : ")
    employee_salary = int(input("employee_salary : "))
    print("""department id / department name \n
        (22,'HR')\n
        (33,'FINANCE')\n
        (99,'LOGISTICS')\n
        (66,'MARKETING')\n
        (55,'IT')\n
        (11,'Administration' )\n """)
    department_id = int(input("department_id : "))

    emp = structure(None, employee_name, employee_email, employee_salary, department_id)  # temp container

    link_py_db=access.cursor()  # link between py and database
    query = """
            INSERT INTO employees (employee_name, employee_email, employee_salary, department_id)
            VALUES (%s, %s, %s, %s) 
            """
    link_py_db.execute(query, (emp.employee_name, emp.employee_email, emp.employee_salary, emp.department_id))
    # taking data from object emp

    access.commit()  # saving data into database

    print("employee added successfully 🥳 ")

#=============================================___remove_employee___=====================================================


def delete_employee(access):
    employee_id_delete = int(input(" enter employee_id to delete : "))
    link_py_db = access.cursor()

    query = """
            delete from employees where employee_id = %s 
            """
    link_py_db.execute(query, (employee_id_delete,))
    access.commit()  # deleting from database



#=============================================___update_employee___=====================================================
def update_employee_single_field(access):


    while True:
        try:
            employee_id = int(input(" enter employee_id to update : "))
        except ValueError:
            print("enter valid employee id : ")
            continue
        link_py_db = access.cursor()

        while True:

            print("What do you want to update?")
            print("1. Name")
            print("2. Email")
            print("3. Salary")
            print("4. Department id ")
            print("5.return to employee id ")

            try:
                choice = int(input("enter the choice number  : "))
            except ValueError:
                print("enter valid choice number ")
                continue

            if choice == 4:

                update_employee_department_id = int(input("enter updated department id : "))
                query = """
                        update employees
                        set department_id = %s
                        where employee_id = %s \
                        """
                link_py_db.execute(query, (update_employee_department_id, employee_id))
                access.commit()


            elif choice == 3:
                update_employee_salary = int(input("enter updated salary : "))
                query = """
                        update employees
                        set employee_salary = %s
                        where employee_id = %s \
                        """
                link_py_db.execute(query, (update_employee_salary, employee_id))
                access.commit()


            elif choice == 2:
                update_employee_email = input("enter updated employee email : ")
                query = """
                        update employees
                        set employee_email = %s
                        where employee_id = %s"""
                link_py_db.execute(query, (update_employee_email, employee_id))
                access.commit()


            elif choice == 1:
                update_employee_name = input("enter updated name : ")
                query = """
                        update employees
                        set employee_name = %s
                        where employee_id = %s"""
                link_py_db.execute(query, (update_employee_name, employee_id))
                access.commit()

            elif choice == 5:
                print(" returned to employee id  ")
                break

            else:
                print("invalid choice")
                continue

        print("do you want to update another employee ?")

        while True:
            try:
                ask_user = input("enter yes or no : ")
                answer = ask_user.lower().strip()  # remove spaces and covert strings to low

            except ValueError :
                print("enter valid answer ")
                continue
            if answer == "yes":
                print("update employee ")
                break

            elif answer == "no":
                print("exiting updating employee")
                return

            else:
                print("enter valid answer ((  yes  //  no  )) ")
                continue


#==============================================___view_employee___======================================================
def view_employee(access):
    link_py_db = access.cursor()
    query = "SELECT employee_id, employee_name, employee_email, employee_salary, department_id FROM employees"
    link_py_db.execute(query)
    rows = link_py_db.fetchall()
    print("Employee List:")
    for row in rows:
        print(row)


