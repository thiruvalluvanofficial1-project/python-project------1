#from database import database_con
from database_eg import database_con
from menu import project_menu

def main_file():
    access = database_con()

    if access:
        print("✅ Database connected successfully")
        project_menu(access)  # menu starts automatically
    else:
        print("❌ Database connection failed")

if __name__ == '__main__':
    main_file()








