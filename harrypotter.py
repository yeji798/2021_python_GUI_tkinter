from tkinter import *

root = Tk()
root.title("해리포터")
root.geometry("640x480+200+100")
root.resizable(False, False)

listbox = Listbox(root, selectmode="single", width=80, height=10)
# listbox.insert(END, "포도")
listbox.pack()

e1 = Entry(root, width=30)
e1.pack()
e1.insert(0, "")

e = Entry(root, width=30)
e.pack()
e.insert(0, "")

def btncmd():
    ee = e.get()
    n = e1.get()
    listbox.insert(END, "{0} : {1}".format(n, ee))
    a = ee.index("!")
    p = ee.count("입학")
    o = ee.count("출첵")
    if a == 0 and p >= 1:
        g = ee[1:]
        listbox.insert(END, "-------{0}님 {1}하셨습니다!-------".format(n, g))
    else:
        pass
    if a == 0 and o >= 1:
        l = ee.index(" ")
        g = ee[1: l]
        g1 = ee[l+1:]
        listbox.insert(END, "-------{0} {1}님 {2}!-------".format(g, n, g1))
    else:
        pass

btn6 = Button(root, text="입력", command=btncmd)
btn6.pack()

root.mainloop()