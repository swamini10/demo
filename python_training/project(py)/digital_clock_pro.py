import tkinter as tk
from tkinter import *
from tkinter import PhotoImage
window=tk.Tk()

canvas1=Canvas(window,width=1600,height=1000,bg="lightblue")
canvas1.pack()
window=Canvas(window,width=230,height=230)
window.place(x=100,y=20)
image=PhotoImage(file='C:\\Users\\SWAMINI\\Desktop\\sv.png')
window.create_image(0,0, anchor = NW,image =image)
f2=Frame(window,bg="lightblue",highlightbackground="black",highlightthickness=1,width=780,height=90)
f2.place(x=200,y=50)

Label(f2,text="SVERI's COLLEGE OF ENGINEERING (POLYTECHNIC),PANDHARPUR \n",font=("calibri",20,"bold"),fg="black",bg="lightpink").place(x=15,y=15)


f3=Frame(window,bg="lightblue",highlightbackground="black",highlightthickness=1,width=400,height=200)
f3.place(x=90,y=270)

Label(f3,text="Group Members:\n11 swamini satish bhandare \n 65 gayatri ramesh vasekar\n67 Akanksha Satish Kavade",font=("calibri",20,"bold"),fg="black",bg="white").place(x=10,y=39)
import time
def times():
    current_time=time.strftime("%I:%M:%S")
    clock.config(text=current_time)
    clock.after(200,times)
clock=Label(window,font=("times",50,"bold"),bg="lightblue")
clock.grid(row=2,column=2,pady=50,padx=850)
times()
digi=Label(window,text=" \n \n\n\n\n\n\n\n\n",font="times 24 bold")
digi.grid(row=0,column=2)
nota=Label(window,text=" digital clock ",font="times 25 bold")
nota.grid(row=1,column=2)
nota=Label(window,text=" hours    minutes    seconds   ",font="times 15 bold")
nota.grid(row=5,column=2)
window.mainloop()




