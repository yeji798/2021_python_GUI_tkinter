from tkinter import *

root = Tk()
root.title("python")
root.geometry("640x480+200+100")
root.resizable(False, False)

# 텍스트 위젯(창) 만들기
txt1 = Text(root, width=30, height=5) # 너비 30, 높이 5의 사용자 입력 창이 만들어짐
txt1.pack()

txt1.insert(END, "글자를 입력하세요") # 텍스트창에 글자를 입력하세요 를 미리 써두기

# 엔트리 만들기 / 엔트리는 사용자 입력 창이지만 엔터를 누를 수 없다. ((예: 아이디나 비밀번호 입력창
e = Entry(root, width=30)
e.pack()
e.insert(0, "한 줄만 입력하세요") # 0번째에 이렇게 넣기

# 동작
def btncmd():
    # 내용출력
    print(txt1.get("1.0", END)) # 1 : 첫 번째 라인, 0 : 0번째 column 위치 / txt1 에 적혀있는 것을 가져오기
    print(e.get()) # e 에 적혀있는 것을 가져오기

    # 내용 삭제
    txt1.delete("1.0", END)
    e.delete(0, END)

btn = Button(root, text="클릭", command=btncmd)
btn.pack()


root.mainloop()