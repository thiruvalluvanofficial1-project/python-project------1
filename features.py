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
    query_1 = """
            INSERT INTO employees (employee_name, employee_email, employee_salary, department_id)
            VALUES (%s, %s, %s,%s) 
            """

    link_py_db.execute(query_1, (emp.employee_name, emp.employee_email, emp.employee_salary,emp.department_id))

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
                        where employee_id = %s 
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
    cursor = access.cursor()
    while True:

            print( """ \n
            VIEW MENU\n
            1. View all employees\n
            2. View one employee (by id)\n
            3. View employees by department name\n
            4. exit view menu\n
                       """)

            choice = input("Enter choice: ")

            # 1️ View all employees
            if choice == "1":
                query = """
                               SELECT 
                                   employees.employee_id,
                                   employees.employee_name,
                                   employees.employee_email,
                                   employees.employee_salary,
                                   department.department_name
                               FROM employees
                               JOIN department
                               ON employees.department_id = department.department_id
                           """
                cursor.execute(query)
                rows = cursor.fetchall()

                print("\nEmployee List:\n")
                for i in rows:
                    print(i)

            # 2️  View one employee
            elif choice == "2":
                emp_id = input("Enter employee id: ")

                query = """
                               SELECT 
                                   employees.employee_id,
                                   employees.employee_name,
                                   employees.employee_email,
                                   employees.employee_salary,
                                   department.department_name
                               FROM employees
                               JOIN department
                               ON employees.department_id = department.department_id
                               WHERE employee_id = %s
                           """
                cursor.execute(query, (emp_id,))
                row = cursor.fetchone()

                if row:
                    print("\nEmployee Details:\n")

                    print(row)
                else:
                    print("Employee not found")

            # 3️ View by department name
            elif choice == "3":
                dept_name = input("Enter department name: ").strip().upper()

                query = """
                               SELECT 
                                   employees.employee_id,
                                   employees.employee_name,
                                   employees.employee_email,
                                   employees.employee_salary,
                                   department.department_name
                               FROM employees
                               JOIN department
                               ON employees.department_id = department.department_id
                               WHERE department.department_name = %s
                           """

                cursor.execute(query, (dept_name,))
                rows = cursor.fetchall()

                if rows:
                    print(f"\nEmployees in {dept_name} department:\n")
                    for i in rows:
                        print(i)

                else:
                    print("No employees found in this department")

            elif choice == "4":
                break
            else:
                print("Invalid choice")
                continue

            while True:

                    print("\nDo you want to view again ?")
                    u = input("enter yes or no : ").lower().strip()
                    if u == "yes":
                        print("view again ")
                        break
                    elif u == "no":
                        return
                    else:
                        print("enter a valid choice ")













