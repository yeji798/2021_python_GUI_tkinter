from tkinter import *

root = Tk()
root.title("python")
root.geometry("640x480+200+100")
root.resizable(False, False)

btn1 = Button(root, text="버튼1")
btn2 = Button(root, text="버튼2")

# btn1.pack()
# btn2.pack()

btn1.grid(row=0, column=0) # row : y , column : x
btn2.grid(row=0, column=1, rowspan=2) # rowspan : 아래쪽으로 몇줄을 더함, column : 옆으로 몇줄을 더함 / 근데 이상하게 안됨 이유를 모르겠음..

root.mainloop()