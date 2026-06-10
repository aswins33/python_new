from tkinter import *

window=Tk()

Label(window,text="customer Name").grid(row=0,column=0)
customer_name=Entry(window)
customer_name.grid(row=0,column=1)

Label(window,text="place").grid(row=1,column=0)
Place = Entry(window)
Place.grid(row=1,column=1)

Label(window,text="Date Of Birth").grid(row=2,column=0)
DOb=Entry(window)
DOb.grid(row=2,column=1)

Button(text="submit").grid(row=3,column=0,columnspan=2)

window.mainloop()