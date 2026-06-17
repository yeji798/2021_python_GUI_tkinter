from random import *
from tkinter import *

root = Tk()
root.title("수학 게임")
root.geometry("640x480+200+100")
root.resizable(False, False)

num1 = str(randrange(1,21))
num2 = str(randrange(1,21))
m = num1 + num2

label = Label(root, text="{0} + {1} = ".format(num1, num2))
label.pack()

e = Entry(root, width=30)
e.pack()

def tf():
    o = int(e.get())
    print(o)
    if o == m:
        print("맞았습니다.")
    else:
        print("틀렸습니다.")

b = Button(root, text="확인", command=tf)
b.pack()

root.mainloop()