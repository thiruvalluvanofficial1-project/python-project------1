import mysql.connector

def database_con():

            connection = mysql.connector.connect(
                host="localhost",
                user="root",
                passwd="@Thiru123",
                database="p1_emp_database")

            print("🎊 connected to database successfully 🎊")
            return connection










