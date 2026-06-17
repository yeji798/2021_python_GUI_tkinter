import tkinter.ttk as ttk
from tkinter import *

root = Tk()
root.title("python")
root.geometry("640x480+200+100")
root.resizable(False, False)

# 콤보 박스
values = [str(i) + "일" for i in range(1,32)] # 1 에서 31까지의 숫자
combobox = ttk.Combobox(root, height=5, values=values)
combobox.pack()
combobox.set("일") # 최초 목록 제목 설정

readonly_combobox = ttk.Combobox(root, height=10, values=values, state="readonly") # height 의 값에 따라 목록을 더 많이 보여줌
readonly_combobox.current(0) # 0번째 인덱스 값 선택
readonly_combobox.pack()

def btncmd():
    print(combobox.get())
    print(readonly_combobox.get())

btn = Button(root, text="클릭", command=btncmd)
btn.pack()

root.mainloop()