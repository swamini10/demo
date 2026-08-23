
from tkinter import *
from tkinter import messagebox
import tkinter

def Ok():

 Uname = e1.get()
 Password = e2.get()

 if (Uname == ''& Password == ''):
     messagebox.showinfo('', 'blank Not allowed')

 elif(Uname == 'Admin' and Password == '123'):
     messagebox.showinfo('','Login Success')
     root.destroy()
 else:
     messagebox.showinfo('', 'Incorrent Username and Password')
root = Tk()
c=Canvas (root,bg='#85E3FF',height=2000,width=2000)
c.pack()

root.title('Login')
root.geometry('300x200')
global e1
global e2

L=Label(root,text="SVERI’s college of engineering polytechnic,pandharpur",font=("Times New Roman",40,"italic"))
L.place(x=200,y=20)
t=Label(root, text='Title of Project :',font=('Times New Roman',30,'italic'))
t.place(x=90,y=350)
a=Label(root, text='Login Page',font=('Times New Roman',30,'italic'))
a.place(x=370,y=350)
g=Label(root, text='Name of Group members:',font=('Times New Roman',20,'italic'))
g.place(x=130,y=430)
s=Label(root,text='1. Swamini Bhandare ',font=('Times New Roman',20,'italic'))
s.place(x=100,y=470)
p=Label(root, text='2. Prachi Honrao',font=('Times New Roman',20,'italic'))
p.place(x=100,y=510)
h=Label(root, text='3. gayatri vasekar',font=('Times New Roman',20,'italic'))
h.place(x=100,y=550)
icon = tkinter.PhotoImage(file ='C:\\Users\\SWAMINI\\Desktop\\sv.png')
label = tkinter.Label(root, image = icon)
label.place(x=70,y=100)

J=Label(root,text='LOGIN PAGE',font=('Times New Roman',20,'bold'))
J.place(x=1070,y=300)
Label(root, text='UserName',font=('Times New Roman',20,'italic')).place(x=1000,y=380)
Label(root, text='Password',font=('Times New Roman',20,'italic')).place(x=1000,y=430)

E1 = Entry(root)
E1.place(x=1200, y=380)

E2 = Entry(root)
E2.place(x=1200, y=430)
E2.config(show='*')

Button(root,text='login',font=('Times New Roman',20,'bold'), command=Ok, height=1,width=9).place(x=1100, y=500)

root.mainloop()

