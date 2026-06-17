from tkinter import *

root = Tk()
root.title("python")
root.geometry("640x480+200+100")
root.resizable(False, False)

Label(root, text="메뉴를 선택해주세요").pack(side="top")

Button(root, text="주문하기").pack(side="bottom")

# 메뉴 프레임
fb = Frame(root, relief="solid", bd=1)
fb.pack(side="left", fill="both", expand=True) # 모양 바꾸기 가능

Button(fb, text="햄버거").pack()
Button(fb, text="치즈버거").pack()
Button(fb, text="치킨버거").pack()

# 음료 프레임
fd = LabelFrame(root, text="음료")
fd.pack(side="right", fill="both", expand=True)
Button(fd, text="콜라").pack()
Button(fd, text="사이다").pack()

root.mainloop()