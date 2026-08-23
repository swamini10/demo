from tkinter import *
from tkinter import messagebox
import tkinter
root=Tk()
root.title('Converter')


#===============variable===============
num=IntVar()
lblbinary=StringVar()
lbldecimal=StringVar()
lblhexa=StringVar()
lbloctal=StringVar()

#===============function===============
def convert():
    if num.get()==0:
        messagebox.showerror('Error','You must enter a number to convert')
    else:
        lblbinary.set(str(bin(num.get())))
        lbldecimal.set(str(num.get()))
        lblhexa.set(str(hex(num.get())))
        lbloctal.set(str(oct(num.get())))

def clear():
    num.set(0)
    lblhexa.set('')
    lblbinary.set('')
    lbloctal.set('')
    lbldecimal.set('')

def exit():
    if messagebox.askyesno('Exit','Do you really want to exit'):
        root.destroy()

Label(root,text='Conversion System',font=('tmes new romon',40,'bold'),bg='lime',fg='blue',relief=RIDGE).pack(pady=70)

n=Label(root,text='Enter Number',font=('tmes new romon',25,'bold'),fg='blue')
n.place(x=300,y=150)

b=Label(root,text='Binary',font=('tmes new romon',25,'bold'),fg='blue')
b.place(x=300,y=230)

d=Label(root,text='Decimal',font=('tmes new romon',25,'bold'),fg='blue')
d.place(x=300,y=310)

h=Label(root,text='HexaDecimal',font=('tmes new romon',25,'bold'),fg='blue')
h.place(x=300,y=390)

o=Label(root,text='Octal',font=('tmes new romon',25,'bold'),fg='blue')
o.place(x=300,y=470)

e1=Entry(root,font='arial 20',fg='blue',justify=CENTER,relief=GROOVE,textvariable=num)
e1.place(x=650,y=160)

e2=Entry(root,font='arial 20',fg='blue',justify=CENTER,relief=GROOVE,textvariable=lblbinary)
e2.place(x=650,y=240)

e3=Entry(root,font='arial 20',fg='blue',justify=CENTER,relief=GROOVE,textvariable=lbldecimal)
e3.place(x=650,y=320)

e4=Entry(root,font='arial 20',fg='blue',justify=CENTER,relief=GROOVE,textvariable=lblhexa)
e4.place(x=650,y=400)

e5=Entry(root,font='arial 20',fg='blue',justify=CENTER,relief=GROOVE,textvariable=lbloctal)
e5.place(x=650,y=480)

btn1=Button(root,text='Converter',font='arial 20 bold',fg='crimson',bg='lime',width=10,command=convert)
btn1.place(x=300,y=600)

btn2=Button(root,text='Clear',font='arial 20 bold',fg='crimson',bg='lime',width=10,command=clear)
btn2.place(x=600,y=600)

btn3=Button(root,text='Exit',font='arial 20 bold',fg='crimson',bg='lime',width=10,command=exit)
btn3.place(x=900,y=600)
L=Label(root,text="SVERI’s college of engineering polytechnic,pandharpur",font=("Times New Roman",30,"italic"))
L.place(x=200,y=20)

g=Label(root, text='Name of Group members:',font=('Times New Roman',30,'italic'))
g.place(x=1080,y=280)
s=Label(root,text='1. Swamini Bhandare ',font=('Times New Roman',30,'italic'))
s.place(x=1100,y=470)
p=Label(root, text='2. Prachi Honrao',font=('Times New Roman',30,'italic'))
p.place(x=1100,y=510)
h=Label(root, text='3. gayatri vasekar',font=('Times New Roman',30,'italic'))
h.place(x=1100,y=550)
icon =tkinter.PhotoImage(file ='C:\\Users\\SWAMINI\\Desktop\\sv.png')
label=tkinter.Label(root, image = icon)
label.place(x=70,y=100)
root.mainloop()

