from tkinter import *

root = Tk()
root.title("python")
# root.geometry("+200+100")
root.geometry("640x480+200+100")
root.resizable(False, False)

# 레이블 만들기 / 레이블은 할 건 없고 그냥 보여주기만 함
label1 = Label(root, text="안녕하세요")
label1.pack()

photo = PhotoImage(file="gui_basic/img/구독.png")
label2 = Label(root, image=photo)
label2.pack()

# 변화주기(?)-텍스트
def change():
    label1.config(text="반갑습니다")

    global photo1 # 이걸 써주지 않으면 아래 거는 실행이 안됨 / 잘 모르지만 아래거를 쓰레기로 처리함(?)
    photo1 = PhotoImage(file="gui_basic/img/신청하기.png")
    label2.config(image=photo1)

bnt1 = Button(root, text="클릭", command=change)
bnt1.pack()

# # 변화주기(?)-이미지
# photo1 = PhotoImage(file="gui_basic/img/신청하기.png")
# def change1():
#     label2.config(image=photo1)

# bnt2 = Button(root, text="선택", command=change1)
# bnt2.pack()

# # 변화주기(?)-글자에서 이미지로
# def change2():
#     label1.config(image=photo1)

# bnt3 = Button(root, text="클릭", command=change2)
# bnt3.pack()

root.mainloop()