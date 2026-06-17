from tkinter import *

# 창 만들기
root = Tk()
root.title("python")
root.geometry("640x480+200+100") # 가로 x 세로 + x좌표 + y좌표
root.resizable(False, False) # x(너비), y(높이) 값 변경 불가 - 창 크기 변경 불가

# 버튼 만들기
btn1 = Button(root, text="버튼1") # root 에 버튼1 이라는 글자가 적힌 버튼을 만들기
btn1.pack() # 이것까지 적어야 버튼이 나옴

btn2 = Button(root, padx=5, pady= 5, text="버튼2") # padx = 버튼의 너비, pady = 버튼의 높이 / 이거는 공간확보
btn2.pack()                                       # 만약 버튼의 이름이 길어지면 크기도 같이 커짐

btn3 = Button(root, width=10, height=10, text="버튼3") # 이거는 아에 버튼 크기를 설정함 / 이름이 길어져도 버튼의 크기는 일정함
btn3.pack()

btn4 = Button(root, fg="yellow", bg="red", text="버튼4") # fg = 글자색, bg = 배경색
btn4.pack()

photo = PhotoImage(file="gui_basic/img/구독.png") # 이미지를 불러옴
btn5 = Button(root, image=photo) # 이미지를 버튼으로 사용함
btn5.pack()

def btncmd(): # btncmd 라는 함수를 만듬
    print("버튼이 클릭되었습니다.")

btn6 = Button(root, text="동작버튼", command=btncmd) # 위에서 만든 함수를 사용함
btn6.pack()

# 창 실행
root.mainloop()