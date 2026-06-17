from tkinter import *

root = Tk()
root.title("글자 수 세기")
root.geometry("640x480+200+100")
root.resizable(False, False)

f = Frame(root)
f.pack()

s = Scrollbar(f)
s.pack(side="right", fill="y")

t = Text(f, width=50, height=10, yscrollcommand=s.set)
t.pack()

def tc():
    g = t.get("1.0", END)
    c = len(g)
    j = c-1
    l.config(text=j)

b = Button(root, text="글자 수 세기", width=13, height=2, command=tc)
b.pack()

l = Label(root, text="")
l.pack()

def tt():
    g = t.get("1.0", END)
    c = len(g)
    u = g.count(" ")
    j = c-1-u
    l1.config(text=j)

b1 = Button(root, text="띄어쓰기 빼기", width=13, height=2, command=tt)
b1.pack()

l1 = Label(root, text="")
l1.pack()

s.config(command=t.yview)

root.mainloop()