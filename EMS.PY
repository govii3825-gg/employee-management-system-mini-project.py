
# DATBASE LINKING
import sqlite3
from manager import*
conn = sqlite3.connect("employee management.db")
cursor = conn.cursor()

# TABLE CREATION (DEPARTMENT)
cursor.execute('''

        CREATE TABLE IF NOT EXISTS Department(
        dept_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name VARCHAR
        )

    ''')

cursor.execute("PRAGMA table_info(Employee)")
print(cursor.fetchall())
# TABLE CREATION (EMPLOYEE)

conn.commit()
cursor.execute("""

            CREATE TABLE IF NOT EXISTS Employee(
            employee_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            age INTEGER,
            dept_id INTEGER,
            designation TEXT,
            salary INTEGER,
            leave_days INTEGER,
            username TEXT UNIQUE,
            password TEXT,
            FOREIGN KEY(dept_id)REFERENCES Department(dept_id)
                            

)

""")


# TABLE CREATION (LEAVE REQUEST)

cursor.execute("""

            CREATE TABLE IF NOT EXISTS Leave_request(
            request_id INTEGER PRIMARY KEY AUTOINCREMENT,
            employee_id INTEGER,
            leave_days INTEGER,
            reason TEXT,
            status TEXT,
            FOREIGN KEY(employee_id)REFERENCES Employee(employee_id)

)

""")

conn.commit()
conn.close()
# REGISTRATION OF DEPT. CREDENTIALS

def add_department():
    conn = sqlite3.connect("employee management.db")
    cursor = conn.cursor()
    dpt_name = input("enter department name:-")
    try:
        cursor.execute('''

            INSERT INTO Department(name)
                    VALUES(?)


                        ''',(dpt_name,))

        conn.commit()
        print("DEPARTMENT ADDED✅")
    except sqlite3.IntegrityError:
        print("departmnet already exists")
    conn.close()


# VIEWING DEPT.PROFILE
def view_department():
    conn = sqlite3.connect("employee management.db")
    cursor = conn.cursor()
    cursor.execute('''


            SELECT * FROM Department



''')
    dept=cursor.fetchall()
    print("department found✅")
    for i in dept:
        print(f"""
-------------------------
Department ID   : {i[0]}
Department Name : {i[1]}
-------------------------
""")
   
    conn.close()


# REGISTRATION OF EMPLOYEE CREDENTIALS

def add_employee():
    conn = sqlite3.connect("employee management.db")
    cursor = conn.cursor()
    try:
        name = input("enter employee name:-")
        age = input("enetr employee age:-")
        dept_id = int(input("enter employee dept id:-"))
        designation = input("enter employee designation:-")
        salary = int(input("enter salary :-"))
        leave_days = input('leave days taken:-')
        username = input("enter employee username:-")
        password = input("enter employee password:-")
        cursor.execute('''
    
    
            INSERT INTO Employee(name,
            age,
            dept_id,
            designation,
            salary,
            leave_days,
            username,
            password)
                VALUES(?,?,?,?,?,?,?,?)
    
    
    
''',(name,age,dept_id,designation,salary,leave_days,username,password))
        conn.commit()
        print("employee added✅")
    except ValueError:
        print("please enter valid numbers for age,dep_id,salary,leave_days")
    except sqlite3.error as e:
        print("database error:",e)
    finally:
        conn.close()



# VIEWING OF EMPLOYEE PROFILE
def view_employee():
    conn = sqlite3.connect("employee management.db")
    cursor = conn.cursor()
    cursor.execute('''
    
            SELECT * FROM Employee 
            
    

''')

    emp = cursor.fetchall()
    if emp:
       print(f"""
-------------------------------
Employee ID : {emp[0]}
Name        : {emp[1]}
Age         : {emp[2]}
Department  : {emp[3]}
Designation : {emp[4]}
Salary      : {emp[5]}
Leave Days  : {emp[6]}
Username    : {emp[7]}
Password    : ********
-------------------------------
""")
    else:
        print("no employee found ❌ ")
    conn.close()

# SEARCH FUNCTION FOR EMPLOYEE PROFILE
def search_employee():
    conn = sqlite3.connect("employee management.db")
    cursor = conn.cursor()
    employee_id = int(input("enter employee id :-"))
    cursor.execute('''
    
            SELECT * FROM Employee WHERE employee_id = ?
    
    
    
                    ''',(employee_id,))
    
    emp = cursor.fetchone()
    if emp:
        print("employee found✅")
        print(f"""
-------------------------------
Employee ID : {emp[0]}
Name        : {emp[1]}
Age         : {emp[2]}
Department  : {emp[3]}
Designation : {emp[4]}
Salary      : {emp[5]}
Leave Days  : {emp[6]}
Username    : {emp[7]}
Password    : *******
-------------------------------
""")
    else:
        print("no employee found")
    
    conn.close()

# UPDATION OF CURRENT DATA EMPLOYEE
def update_employee():
    conn = sqlite3.connect("employee management.db")
    cursor = conn.cursor()
    employee_id = int(input("enter employee id:-"))
    designation = input("enter new designation:-")
    salary = input("enter new salary:-")
    leave_days = input("enter new leave day:-")
    cursor.execute('''
    
            UPDATE Employee SET designation = ?,
                    salary = ?,
                    leave_days = ?
                WHERE employee_id = ?


                        ''',(designation,salary,leave_days,employee_id))
    conn.commit()
    print("employee updated✅")
    conn.close()

# DELETION OF EMPLOYEE DATA
def delete_employee():
    conn = sqlite3.connect("employee management.db")
    cursor = conn.cursor()
    employee_id = int(input("enter an employee id :-"))
    choose = input("are you sure you want to delete the this data? y/n:")
    if choose=="y":
        cursor.execute('''
        
                DELETE FROM Employee WHERE employee_id =?
        
        
        
                    ''',(employee_id,))
        conn.commit()
        print("employee data deleted✅")
    else:
        print("employee data not deleted❌")
    conn.close()


# EMPLOYEE LOGIN 
def employee_login():
    conn = sqlite3.connect("employee management.db")
    cursor = conn.cursor()
    username = input("enter usernanme:-")
    password = input("enter password:-")
    cursor.execute('''
               
                SELECT * FROM Employee 
                WHERE username = ? AND password = ?
                




''',(username,password))
    result=cursor.fetchone()
    if result:
       print("Login succesfull✅")
       conn.close()
       return result
    else:
       print("invalid login❌")
       conn.close()
       return None

# VIEWING EMPLOYEE PROFILE 
def view_my_profile(employee):
    print("\n--------------------------EMPLOYEE PROFILE-----------------------------------")    
    print(f"Employee ID : {employee[0]}")
    print(f"Name        : {employee[1]}")
    print(f"Age         : {employee[2]}")
    print(f"Department  : {employee[3]}")
    print(f"Designation : {employee[4]}")
    print(f"Salary      : {employee[5]}")
    print(f"Leave Days  : {employee[6]}")
    print(f"username    : {employee[7]}")
    
   
# LEAVE REQUEST FOR EMPLOYEE
def apply_leave(employee):
    conn = sqlite3.connect("employee management.db")
    cursor = conn.cursor()
    leave_days = int(input("enter leave days:-"))
    reason = input("enter a reason:-")
    if leave_days > employee[6]:
        print("Not enough leave balance.")
        conn.close()
        return
    cursor.execute('''

                INSERT INTO Leave_request(
                employee_id,
                leave_days,
                reason,
                status
                )
                    VALUES(?,?,?,?)


    ''',(employee[0],leave_days,reason,"Pending"))
    conn.commit()
    print("leave request send successfully✅")
    conn.close()


# DASH FOR LEAVE STATUS EMPLOYEE
def check_leave_status(employee):
    conn = sqlite3.connect("employee management.db")
    cursor = conn.cursor()
    cursor.execute("""

SELECT request_id,
       leave_days,
       reason,
       status
FROM Leave_request
WHERE employee_id = ?

""", (employee[0],))
    requests = cursor.fetchall()
    if requests:

       print("\n===== LEAVE STATUS =====")

    for i in requests:

        print(f"""
Request ID : {i[0]}
Leave Days : {i[1]}
Reason     : {i[2]}
Status     : {i[3]}
-----------------------------
""")

    else:
       print("No leave requests found.")
    conn.close()

#  EMPLOYEE MENU DISPLAY            

def employee_menu(employee):
    while True:
        print("\n-----------------------EMPLOYEE MENU-------------------------------------")
        choice = int(input("1.VIEW MY PROIFILE\n2.APPLY LEAVE\n3.CHECK LEAVE STATUS\n4.LOGOUT\n"))
        if choice==1:
            view_my_profile(employee)
        elif choice==2:
            apply_leave(employee)
        elif choice==3:
            check_leave_status(employee)
        elif choice==4:
            print("successfully logged out")
            break
        else:
            print("invalid choice try again❌")


# MAIN PAGE FUNCTIONS(MANAGER)   
def manager_menu():
    while True:
        print("\n------------------------||MANAGER DASHBOARD||-----------------------------")
        choice = int(input("1.ADD DEPARTMENT🖊️\n2.VIEW DEPARTMENT👓\n3.ADD EMPLOYEE📝\n4.VIEW EMPLOYEE🔬\n5.SEARCH EMPLOYEE🔍\n6.UPDATE EMPLOYEE🛠️\n7.DELETE EMPLOYEE❌\n8.VIEW LEAVE REQUEST\n9.APPROVE LEAVE\n10.REJECT LEAVE\n11.LOGOUT\n"))
        if choice==1:
            add_department()
        elif choice==2:
            view_department()   
        elif choice==3:
            add_employee()
        elif choice==4:
            view_employee()
        elif choice==5:
            search_employee()
        elif choice==6:
            update_employee()
        elif choice==7:
            delete_employee()
        elif choice==8:
            view_leave_request()
        elif choice==9:
            approve_leave()
        elif choice==10:
            reject_leave()
        elif choice==11:
            print("successfully logged out")
            break
        else:
            print("invalid choice,try again..❌")
   

# MAIN MENU (MANAGER DASH)
def main():
    while True:
        print("\n((((((((((((((((((WELCOME TO EMPLOYEE MANAGEMENT SYSTEM))))))))))))))))))")
        print("\n ---------------------||WELCOME TO MANAGER MENU||------------------------")
        choice=int(input("1.ADD MANAGER\n2.VIEW MANAGER\n3.MANAGER LOGIN\n4.EMPLOYEE LOGIN\n5.EXIT\n:-"))
        if choice==1:
            add_manager()
        elif choice==2:
            view_manager()
        elif choice==3:
            if manager_login():
                print("opening manager menu.....")
                manager_menu()
        elif choice==4:
            employee = employee_login()
            if employee:
                employee_menu(employee)
        elif choice ==5:
            print("thank you for using the system----")
            break
        else:
            print("invalid choice,try again❌❌")




main()

