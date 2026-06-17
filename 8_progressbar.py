import time
import tkinter.ttk as ttk
from tkinter import *

root = Tk()
root.title("python")
root.geometry("640x480+200+100")
root.resizable(False, False)

# 프로그래스 바
# # pgb = ttk.Progressbar(root, maximum=100, mode="indeterminate") # indeterminate 는 언제 끝날지 모를 때 씀
# pgb = ttk.Progressbar(root, maximum=100, mode="determinate") # 차는 게 보임 / 실행해 보면 알게 됨
# pgb.start(10) # 10 ms 마다 움직임 / start 를 하면 이 프로그래스 바가 실행됨
# pgb.pack()

# def btncmd():
#     pgb.stop() # 작동 중지

# btn = Button(root, text="중지", command=btncmd)
# btn.pack()
#-------------------------------------------------#
p_var = DoubleVar()
p = ttk.Progressbar(root, maximum=100, length=150, variable=p_var)
p.pack()

def btncmd2():
    for i in range(1,101):
        time.sleep(0.01) # 0.01 초 대기

        p_var.set(i) # p 의 값 설정
        p.update() # 업데이트 / 점점 올라감
        print(p_var.get())


btn = Button(root, text="시작", command=btncmd2)
btn.pack()

root.mainloop()