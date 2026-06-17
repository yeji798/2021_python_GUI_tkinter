import tkinter.messagebox as msgbox
from tkinter import *

root = Tk()
root.title("로그인")
root.geometry("500x300+400+100")
root.resizable(False, False)

# l = []
fm="join_number.txt"

def ij():
    root1 = Toplevel(root)
    root1.title("회원가입")
    root1.geometry("500x300+400+100")
    root1.resizable(False, False)
    
    Label(root1, text="아이디를 입력하세요").grid(row=1, column=0)
    Label(root1, text="비밀번호를 입력하세요").grid(row=2, column=0)

    ji = Entry(root1, width=30)
    ji.grid(row=1, column=1)

    jp = Entry(root1, width=30)
    jp.grid(row=2, column=1)

    def jo():
        a = ji.get()
        b = jp.get()
        if int(len(a)) < 5:
            msgbox.showwarning("경고", "아이디는 5글자 이상으로 해주세요")
            root1.withdraw()
        else:
            if int(len(b)) < 7:
                msgbox.showwarning("경고", "비밀번호는 7글자 이상으로 해주세요")
                root1.withdraw()
            else:
                msgbox.showinfo("알림", "회원가입이 완료되었습니다.")
                ji.delete(0, END)
                jp.delete(0, END)
                root1.withdraw()
        # c = "{0} .{1}".format(a,b)
        # print(c)
        # l.append(c)
        # msgbox.showinfo("알림", "회원가입이 완료되었습니다.")
        # ji.delete(0, END)
        # jp.delete(0, END)
        # root1.withdraw()

    joy = Button(root1, text="회원가입", command=jo)
    joy.grid(row=4, column=0)

    root1.mainloop()

def lg():
    d = i.get()
    e = p.get()
    f = "{0} .{1}".format(d, e)
    k = l.count(f)
    if k == 1:
        msgbox.showinfo("알림", "로그인이 완료되었습니다.")
        i.delete(0, END)
        p.delete(0, END)
    elif k == 0:
        msgbox.showerror("에러", "없는 아이디입니다. 회원가입을 해주세요")
        i.delete(0, END)
        p.delete(0, END)

injoy = Button(root, width=8, height=3, text="회원가입", command=ij)
login = Button(root, width=8, height=3, text="로그인", command=lg)
injoy.grid(row=0, column=2)
login.grid(row=3, column=1)

Label(root, text="아이디를 입력하세요").grid(row=1, column=0)
Label(root, text="비밀번호를 입력하세요").grid(row=2, column=0)

i = Entry(root, width=30)
i.grid(row=1, column=1)

p = Entry(root, width=30)
p.grid(row=2, column=1)

root.mainloop()