from tkinter import *
import pymysql

window=Tk()
Connection=pymysql.connect(user="root",host="localhost",password="1234",database="company")
cursor=Connection.cursor()

def SaveCustomer():
    sql=f"INSERT INTO EMPLOYEES(name,salary,address)VALUES('{customer_name.get()}','{salary.get()}','{address.get()}');"
    cursor.execute(sql)
    Connection.commit()
    print("New Customer created")


def Deletecustomer():
    sql=f"DELETE FROM EMPLOYEES WHERE name = '{customer_name.get()}';"
    cursor.execute(sql)
    Connection.commit()
    print("Employee deleted")


Label(window,text="customer Name").grid(row=0,column=0)
customer_name=Entry(window)
customer_name.grid(row=0,column=1)

Label(window,text="Salary").grid(row=1,column=0)
salary= Entry(window)
salary.grid(row=1,column=1)

Label(window,text="Address").grid(row=2,column=0)
address=Entry(window)
address.grid(row=2,column=1)

Button(text="submit",command=SaveCustomer).grid(row=3,column=0,columnspan=2)
Button(text="Delete",command=Deletecustomer).grid(row=4,column=0,columnspan=2)

window.mainloop()