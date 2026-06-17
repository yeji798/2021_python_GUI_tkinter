from tkinter import *

root = Tk()
root.title("python")
root.geometry("640x480+200+100")
root.resizable(False, False)

# 체크버튼
chkvar = IntVar() # chkver 에 int 형으로 값을 저장
chkbox = Checkbutton(root, text="오늘 하루 보지 않기", variable=chkvar)
# chkbox.select() # 자동 선택 처리
# chkbox.deselect() # 선택 해제 처리
chkbox.pack()

chkvar1 = IntVar()
chkbox1 = Checkbutton(root, text="일주일 동안 보지 않기", variable=chkvar1)
chkbox1.pack()

def btncmd():
    print(chkvar.get()) # 0 : 선택 해제, 1 : 선택됨
    print(chkvar1.get())


btn = Button(root, text="클릭", command=btncmd)
btn.pack()


root.mainloop()