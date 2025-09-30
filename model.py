from tkinter import *
from logic import RPC 
def rock():
    a = "rock"
    global g
    g = RPC()
    r = g.play(a)
    result_label.config(text=r)
    a_labek.config(text =a)

def scissor():
    a = "scissor"
    g = RPC()
    r = g.play(a)
    result_label.config(text=r)
    a_labek.config(text =a)
def paper():
    a = "paper"
    g = RPC()
    r = g.play(a)
    result_label.config(text=r)
    a_labek.config(text =a)
win = Tk()
win.title("ROCK PAPER SCISSOR")

win.geometry("800x600")
photo = PhotoImage(file= "ChatGPT Image Sep 30, 2025, 07_11_57 PM.png")
label = Label(win, image=photo)
label.pack()
p1 = PhotoImage(file = "rpc/rock.png")
sm =p1.subsample(5,5)
p2= PhotoImage(file = "rpc/scissor.png")
sm2=p2.subsample(5,5)
p3= PhotoImage(file = "rpc/paper.png")
sm3=p3.subsample(5,5)
l = Label(win,text="you choosed",font=("Times New Roman",20),bg = "Black", fg = "white")
l.place(x=800,y=950)

result_label = Label(win, text="", font=("Times New Roman", 30), fg="red", bg="white")
result_label.place(relx=0.5, rely=0.2, anchor="center")
a_labek = Label(win,text="", font=("Times New Roman",20),fg = "green" )
a_labek.place(x=1000,y = 950)
button1 = Button(win,text="rock" ,font=("Times New Roman" , 60 ), command=rock,image=sm)
button1.place(x = 400,y = 700)
button1.pack
button0 = Button(win,text="scissor",font=("Times New Roman" , 60 ),command=scissor,image = sm2)
button0.place(x = 800,y = 700)
button0.pack
button2 = Button(win,text="paper",font=("Times New Roman" , 60 ),command=paper,image=sm3)
button2.place(x = 1300,y = 700)
button2.pack
win.mainloop()