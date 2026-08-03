import sqlite3
conn = sqlite3.connect("employee management.db")
cursor = conn.cursor()


# TABLE CREATION (MANAGER)
cursor.execute('''
 
        CREATE TABLE IF NOT EXISTS Manager(
        manager_id INTEGER PRIMARY KEY AUTOINCREMENT UNIQUE,
        name VARCHAR,
        user_name TEXT UNIQUE,
        password VARCHAR,
        email VARCHAR,
        phone_no  VARCHAR

        )



''')

# MANAGER REGISTRATION

def add_manager():
    conn = sqlite3.connect("employee management.db")
    cursor = conn.cursor()
    name = input("enter manager name:-")
    user_name = input("enter your user nanme:-")
    password = input("enter your password:-")
    email = input("enter your email adddress :-")
    ph = input("enter your phone number:-")
    try:
        cursor.execute('''

          INSERT INTO Manager(
            name,user_name,password,email,phone_no)
                VALUES(?,?,?,?,?)




        ''',(name,user_name,password,email,ph))

        conn.commit()
        print("manger added ✅")
    except sqlite3.IntegrityError:
        print("⚠️ username already exists,please choose another username.")
    finally:
        conn.close()

# VIEWING MANAGER PROFILE

def view_manager():
    conn = sqlite3.connect("employee management.db")
    cursor = conn.cursor()
    cursor.execute('''

               SELECT * FROM Manager 



     ''')
    managertable = cursor.fetchall()
    print("MANAGER FOUND✅")
    for i in managertable:
        print(f"""
---------------------------------------
Manager ID   : {i[0]}
Name         : {i[1]}
Username     : {i[2]}
password     : ********
Email        : {i[4]}
Phone        : {i[5]}
---------------------------------------
""")
    conn.close()

# MANAGER LOGIN PAGE
def manager_login():
    conn = sqlite3.connect("employee management.db")
    cursor = conn.cursor()
    user_name = input("enter username :-")
    password = input("enter password:-")
    cursor.execute('''
    
            SELECT * FROM Manager WHERE user_name = ? AND password = ?
    
    

    ''',(user_name,password))

    result=cursor.fetchone()
    if result:
        print("Login successfull✅")
        conn.close()
        return True
    
    else:
        print("invalid login")
        conn.close()
        return False
  
conn.close()

# LEAVE REQUEST FROM EMPLOYEE TO MANAGER 

def view_leave_request():
    conn = sqlite3.connect("employee management.db")
    cursor = conn.cursor()
    cursor.execute('''

            SELECT * FROM Leave_request




''')

    leave = cursor.fetchall()
    if leave:
        print("leave request found✅")

    for i in leave:
        print(f"""
---------------------------------------
Request ID  : {i[0]}
Employee ID : {i[1]}
Leave Days  : {i[2]}
Reason      : {i[3]}
Status      : {i[4]}
---------------------------------------
""")
    else:
        print("no request found❌")
    conn.close()

# LEAVE APPROVAL DASH
def approve_leave():
    conn = sqlite3.connect("employee management.db")
    cursor = conn.cursor()
    request_id = int(input("enter id:-"))
    cursor.execute('''


            SELECT * FROM Leave_request
            WHERE request_id = ?


    ''',(request_id,))
    request = cursor.fetchone()
    if request:
        cursor.execute('''

            UPDATE Leave_request SET status = "Approved"
            WHERE request_id = ?

        ''',(request_id,))

        conn.commit()
        print("Leave approved successfully✅")
    else:
        print("Leave request not found❌")
 
    conn.close() 

#  LEAVE REJECTION DASH
def reject_leave():
    conn = sqlite3.connect("employee management.db")
    request_id = int(input("enter id:-"))
    cursor = conn.cursor()
    cursor.execute('''

            SELECT * FROM Leave_request
            WHERE request_id = ?


        ''',(request_id,))
    request= cursor.fetchone()
    if request:
        cursor.execute('''
        
            UPDATE Leave_request
            SET status = "Rejected"
            WHERE request_id = ?
        
        ''',(request_id,))
        conn.commit()
        print("leave rejected successfully❌ ")
    else:
        print("leave request not found")
    conn.close()






