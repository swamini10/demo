
from tkinter import messagebox
top = TK()
top.geometry("100x100")
def helloCallBack_B1():
    msg1=messagebox.showinfo("Hello Python ","This Is First Message Box")
B1=Button(top,text='Button 1',command =helloCallBack_B1)
B1.place(x=50,y=50)

def helloCallBack_B2():
    msg2=messagebox.showinfo("Hello Python ","This Is First Message Box")
B2=Button(top,text='Button 1',command =helloCallBack_B2)
B2.place(x=50,y=50)

top.mainloop()