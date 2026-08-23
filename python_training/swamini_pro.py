
from tkinter import *
from tkinter import PhotoImage
import tkinter as tk
root=Tk()
#clg name
Label(text="SVERI's COLLEGE OF POLYTECHNIC,PANDHARPUR \n\n BILL MANGEMENT",bg="black",fg="white",font=("calibri",33),width="300",height="4").pack()
window=Canvas(root,width=230,height=250)

window.place(x=1.13,y=1.33)
image=PhotoImage(file='C:\\Users\\SWAMINI\\Desktop\\sv.png')
window.create_image(0,0, anchor = NW,image =image)


def Reset():
    entry_dosa.delete(0,END)
    entry_cookies.delete(0,END)
    entry_Tea.delete(0,END)
    entry_cofee.delete(0,END)
    entry_juice.delete(0,END)
    entry_pancakes.delete(0,END)
    entry_eggs.delete(0,END)
    entry_vegthali.delete(0,END)
    entry_nonvegthali.delete(0,END)
    entry_biryani.delete(0,END)

def Total():
    try:a1=int(dosa.get())
    except: a1=0

    try:a2=int(cookies.get())
    except: a2=0

    try:a3=int(Tea.get())
    except: a3=0

    try:a4=int(cofee.get())
    except: a4=0

    try:a5=int(juice.get())
    except: a5=0

    try:a6=int(pancakes.get())
    except: a6=0

    try:a7=int(eggs.get())
    except: a7=0

    try:a8=int(VegThali.get())
    except: a8=0

    try:a9=int(nonvegThali.get())
    except: a9=0

    try:a10=int(Biryani.get())
    except: a10=0

    # define cost of each item per quantity
    c1=60*a1
    c2=30*a2
    c3=10*a3
    c4=30*a4
    c5=20*a5
    c6=10*a6
    c7=7*a7
    c8=180*a8
    c9=230*a9
    c10=120*a10

    lbl_total=Label(f2,font=('aria',20,'bold'),text="Total",width=16,fg="lightyellow",bg="black")
    lbl_total.place(x=0,y=50)

    entry_total=Entry(f2,font=('aria',20,'bold'),textvariable=Total_bill,bd=6,width=15,bg="lightgreen")
    entry_total.place(x=20, y=100)

    totalcost=c1+c2+c3+c4+c5+c6+c7+c8+c9+c10
    string_bill = "Rs.", str(' %.2f' % totalcost)
    Total_bill.set(string_bill)


#MENU CARD
f=Frame(root,bg="lightgreen",highlightbackground="black",highlightthickness=1,width=420,height=400)
f.place(x=130,y=278)

Label(f,text="Menu",font=("Gabriola",50,"bold"),fg="black",bg="lightgreen").place(x=40,y=0)

Label(f,font=("Lucida Calligraphy",15,'bold'),text="Dosa.........Rs.60/plate",fg="black",bg="lightgreen").place(x=10,y=110)
Label(f,font=("Lucida Calligraphy",15,'bold'),text="Cookies......Rs.30/plate",fg="black",bg="lightgreen").place(x=10,y=140)
Label(f,font=("Lucida Calligraphy",15,'bold'),text="Tea..........Rs.10/cup",fg="black",bg="lightgreen").place(x=10,y=200)
Label(f,font=("Lucida Calligraphy",15,'bold'),text="Cofee.......Rs.30/cup",fg="black",bg="lightgreen").place(x=10,y=170)
Label(f,font=("Lucida Calligraphy",15,'bold'),text="juice........Rs.20/glass",fg="black",bg="lightgreen").place(x=10,y=230)
Label(f,font=("Lucida Calligraphy",15,'bold'),text="Pancakes.....Rs.10/pack",fg="black",bg="lightgreen").place(x=10,y=260)
Label(f,font=("Lucida Calligraphy",15,'bold'),text="Eggs.........Rs.7/egg",fg="black",bg="lightgreen").place(x=10,y=290)
Label(f,font=("Lucida Calligraphy",15,'bold'),text="Veg Thali....Rs.180/plate",fg="black",bg="lightgreen").place(x=10,y=290)
Label(f,font=("Lucida Calligraphy",15,'bold'),text="Nonveg Thali.Rs.230/plate",fg="black",bg="lightgreen").place(x=10,y=320)
Label(f,font=("Lucida Calligraphy",15,'bold'),text="Biryani......Rs.120/plate",fg="black",bg="lightgreen").place(x=10,y=350)

# BILL
f2=Frame(root,bg="lightyellow",highlightbackground="black",highlightthickness=1,width=500,height=210)
f2.place(x=1000,y=250)

Bill=Label(f2,text="Bill",font=('Lucida Calligraphy',25,'bold'),bg="lightyellow")
Bill.place(x=80,y=10)

#group member
f3=Frame(root,highlightbackground="black",highlightthickness=1,width=570,height=290)
f3.place(x=1000,y=530)
G=Label(f3,text="Title of Project :",font=('Showcard Gothic',25,'bold'))
G.place(x=40,y=10)
t=Label(f3,text="bill Mangement ",font=("Showcard Gothic",25,"bold"))
t.place(x=180,y=50)

t=Label(f3,text="Group_member",font=("Bodoni MT Black",26,"bold"))
t.place(x=100,y=100)

t=Label(f3,text="1) SWAMINI SATISH BHANDARE ",font=('aria',17,'bold'))
t.place(x=0,y=153)
t=Label(f3,text="2) GAYATRI RAMESH VASEKAR ",font=('aria',16,'bold'))
t.place(x=0,y=193)
t=Label(f3,text="3) ANITA PARSHURAM SHINDE ",font=('aria',16,'bold'))
t.place(x=0,y=233)


# ENTRY WORK
f1=Frame(root,bd=5,height=370,width=300,relief=RAISED)
f1.pack()

dosa=StringVar()
cookies=StringVar()
Tea=StringVar()
cofee=StringVar()
juice=StringVar()
pancakes=StringVar()
eggs=StringVar()
VegThali=StringVar()
nonvegThali=StringVar()
Biryani=StringVar()
Total_bill=StringVar()


# Label
lbl_dosa=Label(f1,font=("aria",20,'bold'),text="Dosa",width=12,fg="blue4")
lbl_cookies=Label(f1,font=("aria",20,'bold'),text="Cookies",width=12,fg="blue4")
lbl_Tea=Label(f1,font=("aria",20,'bold'),text="Tea",width=12,fg="blue4")
lbl_cofee=Label(f1,font=("aria",20,'bold'),text="Cofee",width=12,fg="blue4")
lbl_juice=Label(f1,font=("aria",20,'bold'),text="Juice",width=12,fg="blue4")
lbl_pancakes=Label(f1,font=("aria",20,'bold'),text="Pancakes",width=12,fg="blue4")
lbl_eggs=Label(f1,font=("aria",20,'bold'),text="Eggs",width=12,fg="blue4")
lbl_vegthali=Label(f1,font=("aria",20,'bold'),text="Veg Thali",width=12,fg="blue4")
lbl_nonvegthali=Label(f1,font=("aria",20,'bold'),text="Nonveg Thali",width=12,fg="blue4")
lbl_biryani=Label(f1,font=("aria",20,'bold'),text="Biryani",width=12,fg="blue4")

lbl_dosa.grid(row=1,column=0)
lbl_cookies.grid(row=2,column=0)
lbl_Tea.grid(row=3,column=0)
lbl_cofee.grid(row=4,column=0)
lbl_juice.grid(row=5,column=0)
lbl_pancakes.grid(row=6,column=0)
lbl_eggs.grid(row=7,column=0)
lbl_vegthali.grid(row=8,column=0)
lbl_nonvegthali.grid(row=9,column=0)
lbl_biryani.grid(row=10,column=0)

# Entry
entry_dosa=Entry(f1,font=("aria",20,'bold'),textvariable=dosa,bd=6,width=8,bg="lightpink")
entry_cookies=Entry(f1,font=("aria",20,'bold'),textvariable=cookies,bd=6,width=8,bg="lightpink")
entry_Tea=Entry(f1,font=("aria",20,'bold'),textvariable=Tea,bd=6,width=8,bg="lightpink")
entry_cofee=Entry(f1,font=("aria",20,'bold'),textvariable=cofee,bd=6,width=8,bg="lightpink")
entry_juice=Entry(f1,font=("aria",20,'bold'),textvariable=juice,bd=6,width=8,bg="lightpink")
entry_pancakes=Entry(f1,font=("aria",20,'bold'),textvariable=pancakes,bd=6,width=8,bg="lightpink")
entry_eggs=Entry(f1,font=("aria",20,'bold'),textvariable=eggs,bd=6,width=8,bg="lightpink")
entry_vegthali=Entry(f1,font=("aria",20,'bold'),textvariable=VegThali,bd=6,width=8,bg="lightpink")
entry_nonvegthali=Entry(f1,font=("aria",20,'bold'),textvariable=nonvegThali,bd=6,width=8,bg="lightpink")
entry_biryani=Entry(f1,font=("aria",20,'bold'),textvariable=Biryani,bd=6,width=8,bg="lightpink")


entry_dosa.grid(row=1,column=1)
entry_cookies.grid(row=2,column=1)
entry_Tea.grid(row=3,column=1)
entry_cofee.grid(row=4,column=1)
entry_juice.grid(row=5,column=1)
entry_pancakes.grid(row=6,column=1)
entry_eggs.grid(row=7,column=1)
entry_vegthali.grid(row=8,column=1)
entry_nonvegthali.grid(row=9,column=1)
entry_biryani.grid(row=10,column=1)

# buttons
btn_reset=Button(f1,bd=5,fg="black",bg="lightblue",font=("ariel",16,'bold'),width=10,text="Reset",command=Reset)
btn_reset.grid(row=18,column=0)

btn_total=Button(f1,bd=5,fg="black",bg="lightblue",font=("ariel",16,'bold'),width=10,text="Total",command=Total)
btn_total.grid(row=18,column=1)

root.mainloop()