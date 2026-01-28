import mysql.connector

def database_con():
    admin_access = "root"
    db = "project_1_employes_details"
    # host='localhost', user='root', password='@Thiru123', database='project_1_employes_details

    host = input("enter host name : "),
    user = input("enter user name : "),
    password = input("enter password : "),
    database_name = input("enter database name you want to connect : ")
    if user!=admin_access or database_name!=db :
        print("your are not authorized to access this database")
        return None
    else:
        try:
            connection = mysql.connector.connect (
                host=host,
                user=user,
                passwd=password,
                database=database_name
                )
            print("🎊 connected to database successfully 🎊")
            return connection

        except mysql.connector.errors as connection_error:
            print(connection_error, "connection failed try to re connect database with correct inputs ")
            return None









