from tkinter import*
import tkinter.messagebox as msgbox
from random import *

root = Tk()
root.title("랜덤(악어)")
root.geometry("640x480+200+100")
root.resizable(False,False)

lm = 0
lm1 = 0
lm2 = 0
lm3 = 0
lm4 = 0
u = randrange(1,5)
print(u)
um = 0

def bm():
    global lm
    global u
    if lm == 0:
        l.config(text="눌림")
        lm = 1
        u =+ 1
        if um == u:
            la = Label(root, text="당첨!!")
            la.grid(row= 3, column=5)
        else:
            pass
    elif lm == 1:
        msgbox.showerror("경고", "이미 눌러져 있는 버튼입니다.")
l = Label(root, text="안눌림")
l.grid(row=0, column=0)
b = Button(root, text="클릭", command=bm)
b.grid(row=1, column=0)

def bm1():
    global lm1
    global u
    if lm1 == 0:
        l1.config(text="눌림")
        lm1 = 1
        u =+ 1
        if um == u:
            la = Label(root, text="당첨!!")
            la.grid(row= 3, column=5)
        else:
            pass
    elif lm1 == 1:
        msgbox.showerror("경고", "이미 눌러져 있는 버튼입니다.")
l1 = Label(root, text="안눌림")
l1.grid(row=0, column=1)
b1 = Button(root, text="클릭", command=bm1)
b1.grid(row=1, column=1)

def bm2():
    global lm2
    global u
    if lm2 == 0:
        l2.config(text="눌림")
        lm2 = 1
        u =+ 1
        if um == u:
            la = Label(root, text="당첨!!")
            la.grid(row= 3, column=5)
        else:
            pass
    elif lm2 == 1:
        msgbox.showerror("경고", "이미 눌러져 있는 버튼입니다.")
l2 = Label(root, text="안눌림")
l2.grid(row=0, column=2)
b2 = Button(root, text="클릭", command=bm2)
b2.grid(row=1, column=2)

def bm3():
    global lm3
    global u
    if lm3 == 0:
        l3.config(text="눌림")
        lm3 = 1
        u =+ 1
        if um == u:
            la = Label(root, text="당첨!!")
            la.grid(row= 3, column=5)
        else:
            pass
    elif lm3 == 1:
        msgbox.showerror("경고", "이미 눌러져 있는 버튼입니다.")
l3 = Label(root, text="안눌림")
l3.grid(row=0, column=3)
b3 = Button(root, text="클릭", command=bm3)
b3.grid(row=1, column=3)

def bm4():
    global lm4
    global u
    if lm4 == 0:
        l4.config(text="눌림")
        lm4 = 1
        u =+ 1
        if um == u:
            la = Label(root, text="당첨!!")
            la.grid(row= 3, column=5)
        else:
            pass
    elif lm4 == 1:
        msgbox.showerror("경고", "이미 눌러져 있는 버튼입니다.")
l4 = Label(root, text="안눌림")
l4.grid(row=0, column=4)
b4 = Button(root, text="클릭", command=bm4)
b4.grid(row=1, column=4)

root.mainloop()