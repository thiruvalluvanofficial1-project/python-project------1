from database import database_con
from menu import f_menu

def p_main():
    access = database_con()

    if access:
        print("✅ Database connected successfully")
        f_menu(access)  # menu starts automatically
    else:
        print("❌ Database connection failed")

if __name__ == '__main__':
    p_main()








