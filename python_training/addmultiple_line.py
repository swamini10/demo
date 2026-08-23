

from tkinter import  *
top= Tk()
top.geometry("700x350")
Canvas=Canvas(top,width=500,height=300)
Canvas.pack()
Canvas.create_line(100,200,200,35,fill='green',width=5)
Canvas.create_line(500,500,200,35,fill='red',width=5)
Canvas.create_line(400,500,200,35,fill='blue',width=5)
Canvas.create_line(300,500,200,35,fill='purple',width=5)
Canvas.create_line(200,500,200,35,fill='white',width=5)
Canvas.create_line(100,500,200,35,fill='yellow',width=5)

top.mainloop()
