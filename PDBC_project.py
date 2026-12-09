
# Student Management System
# 1. Database Setup

# 2. ------ Python-MySQL Connectivity ------

from mysql import connector

def get_connection():
    conn = connector.connect(
        user = 'root',
        password = 'root',
        host = 'localhost',
        port = 3306,
        database = 'student_db'
    )
    return conn
    

#  ------ A. Student Record Management -------

# 1. -------------add student------------

def add_student():
    id = int(input('Enter Student registration number : '))
    name = (input('Enter Name of the student : '))
    course = (input('Enter Course : '))
    fee = int(input('Enter Total course fees : '))
    pfee = int(input('Enter Fees paid by the student: '))
    
    value = (id,name,course,fee,pfee)
    query = ('insert into students values(%s,%s,%s,%s,%s)')
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(query,value)
    conn.commit()
    print('Add Records Successfully...')

# add_student()

# 2. ------------- update_student ------------

def update_student():
    id = int(input('Enter Student registration number: '))

    print('1. Update Name')
    print('2. Update Course')
    print('3. Update Total Fees')
    print('4. Update Paid Fees')
    
    choice = int(input('Enter your choice: '))
    
    conn = get_connection()
    cursor = conn.cursor()
    if choice == 1:
        name = input("Enter Update Name: ")
        cursor.execute("update students set student_name = %s where reg_no = %s",(name,id))
        conn.commit()
        print('Update Name Successfully..... ')
        
    elif choice == 2:
        course = input("Enter Updated Course: ")
        cursor.execute("update students set course_name = %s where reg_no = %s ",(course,id))
        conn.commit()
    
    elif choice == 3:
        fee = input("Enter Update Course Name: ")
        cursor.execute("update students set fee = %s where reg_no = %s ",(fee,id))
        conn.commit()
        
    elif choice == 4:
        pfee = input("Enter Updated Paid Fees: ")
        cursor.execute("update students set pfee = %s where reg_no = %s ",(pfee,id))
        conn.commit()
    
    else:
        print("Invalid Choice")
        
        
# update_student()

# 3.  ------------- Delete Student ------------

def delete_student():
    id = int(input('Enter Student registration number: '))
    
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("delete from students WHERE reg_no = %s",(id,))
    conn.commit()
    print('Delect Record Successfully..... ')
    
# delete_student()

# 4.  ------------- View All Students ------------

def view_all_students():
    
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute('select * from students')
    records = cursor.fetchall()
    for record in records:
        print(record)
        
# view_all_students()

# 5. ------------- Search Student By Reg ------------

def search_student_by_reg():
    
    id = int(input('Enter Student registration number: '))
    
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("select * from students where reg_no = %s",(id,))
    record = cursor.fetchone()
    print(record)
    
# search_student_by_reg()

# 6. ------------- Search Student By Reg ------------
def view_students_by_course():
    
    course = (input('Enter Course: '))
    conn = get_connection()
    cursor = conn.cursor() 
    
    cursor.execute("select * from students where course_name = %s",(course,))
    record = cursor.fetchall()
    for rec in record:
        print(rec)
        
# view_students_by_course()


# ------------ B. Fee Management and Analysis---------

# 7.  ------------ calculate total revenue ---------

def calculate_total_revenue():
    
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute("select sum(paid_fees) as Total_Revenue from students")
    record = cursor.fetchone()
    print(f"Total Revenue : {record['Total_Revenue']}")
    
# calculate_total_revenue()

# 8.  ------------ calculate pending fees ---------

def calculate_pending_fees():
    
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute("select sum(total_fees) from students")
    total_fee = cursor.fetchone()
    
    cursor.execute("select sum(paid_fees) from students")
    paid_fee = cursor.fetchone()
   
    
    print(f"Pending Fees : {total_fee['sum(total_fees)'] - paid_fee['sum(paid_fees)']}")

# calculate_pending_fees()
    
# 9. ------------ count total students() ---------

def count_total_students():
    
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute("select count(*) from students")
    record = cursor.fetchone()
    print(f"Total Student : {record['count(*)']}")
    
# count_total_students()

# 10. ------------ count students by course() ---------

def count_students_by_course():
    
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute("select course_name, count(*) from students group by course_name")
    records = cursor.fetchall()
    for record in records:
        print(record["course_name"],":", record["count(*)"])
        
# count_students_by_course()

# 11. ------------ count completed students() ---------

def count_completed_students():
    
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute("select count(*) from students where total_fees = paid_fees")
    record = cursor.fetchall()
    for rec in record:
        print(f" Paid Full Fees Student Count: {rec['count(*)']}" )
        
# count_completed_students()


# 12. ------------ count pending students() ---------

def count_pending_students():
    
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute("select count(*) from students where total_fees != paid_fees")
    record = cursor.fetchone()
    print(f" Pending Fees Student Count: {record['count(*)']}")
    
# count_pending_students()

# 13. ------------ display pending fees status() ---------

def display_pending_fees_status():
    
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute("select * from students")
    records = cursor.fetchall()
    for record in records:
        if record["total_fees"] == record["paid_fees"]:
            print("Paid Fees")
        else:
            print("Pending Fees")
            
# display_pending_fees_status()

# 13. ------------ display pending fees status() ---------

def display_pending_fees_status():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("select * from students")
    records = cursor.fetchall()
    for record in records:
        if record["paid_fees"] < record["total_fees"]:
            pending_fees = record["total_fees"] - record["paid_fees"]

            print("Registration Number:", record["reg_no"])
            print("Student Name:", record["student_name"])
            print("Course Name:", record["course_name"])
            print("Total Fees:", record["total_fees"])
            print("Paid Fees:", record["paid_fees"])
            print("Pending Fees:", pending_fees)
            print("Status: Pending Fees")
            print("-" * 40)

        else:
            print("Registration Number:", record["reg_no"])
            print("Student Name:", record["student_name"])
            print("Course Name:", record["course_name"])
            print("Total Fees:", record["total_fees"])
            print("Paid Fees:", record["paid_fees"])
            print("Pending Fees: 0")
            print("Status: Paid Fees")
            print("-" * 40)
            
# display_pending_fees_status()

#  ------------- C. Additional Analysis -----------

# 14. ------------ display course revenue() ---------

def display_course_revenue():
    
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute("select course_name , sum(paid_fees) as total_revenue from students group by course_name")
    records = cursor.fetchall()
    for record in records:
        print("Course Name:", record["course_name"])
        print("Total Revenue:", record["total_revenue"])
        print("-" * 40)
        
# display_course_revenue()

# 15. ------------ display top fee pending students() ---------

def display_top_fee_pending_students():
    
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute("""select * , (total_fees - paid_fees) as pending_fees from students
                   where (total_fees - paid_fees) = (
                       select max(total_fees - paid_fees) from students) and total_fees > paid_fees
                       """)
    records = cursor.fetchall()
    
    for record in records:
        print("Registration Number:", record["reg_no"])
        print("Student Name:", record["student_name"])
        print("Course Name:", record["course_name"])
        print("Total Fees:", record["total_fees"])
        print("Paid Fees:", record["paid_fees"])
        print("Pending Fees:", record["pending_fees"])
        print("-" * 40)
        
# display_top_fee_pending_students()

# 16. ------------ display course fee summary() ---------

def display_course_fee_summary():
    
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute("""select course_name, sum(total_fees) as Total_Fees, 
                   sum(paid_fees) as Total_Paid_Fees , sum(total_fees - paid_fees) as Pending_Fees
                   from students group by course_name
                   """)
    records = cursor.fetchall()
    for record in records:
        print(record)
        
# display_course_fee_summary()


# ------------ 4. Create a Menu-Driven System ------------

def main_menu():
    
    while True:

        print("\n========== STUDENT MANAGEMENT SYSTEM ==========")
        print("1. Add Student")
        print("2. Update Student")
        print("3. Delete Student")
        print("4. View All Students")
        print("5. Search Student by Registration Number")
        print("6. View Students by Course")
        print("7. Calculate Total Revenue")
        print("8. Calculate Total Pending Fees")
        print("9. Count Total Students")
        print("10. Course-wise Student Count")
        print("11. Count Students with Completed Fees")
        print("12. Count Students with Pending Fees")
        print("13. Display Pending Fees Status")
        print("14. Display Course-wise Revenue")
        print("15. Display Students with Highest Pending Fees")
        print("16. Display Course-wise Fee Summary")
        print("0. Exit")

        choice = int(input("\nEnter Your Choice:"))
        
        if choice == 1:
            add_student()
        elif choice == 2:
            update_student()
        elif choice == 3:
            delete_student()
        elif choice == 4:
            view_all_students()
        elif choice == 5:
            search_student_by_reg()
        elif choice == 6:
            view_students_by_course()
        elif choice == 7:
            calculate_total_revenue()
        elif choice == 8:
            calculate_pending_fees()
        elif choice == 9:
            count_total_students()
        elif choice == 10:
            count_students_by_course()
        elif choice == 11:
            count_completed_students()
        elif choice == 12:
            count_pending_students()
        elif choice == 13:
            display_pending_fees_status()
        elif choice == 14:
            display_course_revenue()
        elif choice == 15:
            display_top_fee_pending_students()
        elif choice == 16:
            display_course_fee_summary()
        elif choice == 0:
            print("Thank You! Exiting Student Management System...")
            break
        
        else:
            print("Invalid Choice! Please Enter a Number Between 0 and 16.")
    
# main_menu()