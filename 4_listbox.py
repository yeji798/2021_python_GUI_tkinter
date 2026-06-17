from tkinter import *

root = Tk()
root.title("python")
root.geometry("640x480+200+100")
root.resizable(False, False)

# 리스트 박스
listbox = Listbox(root, selectmode="extended", height=0) # selectmode 에 extended 를 집어넣으면 여러개를 선택가능 / single 을 넣으면 한 개만 선택 가능
listbox.insert(0, "사과")  # ㄴ> 그리고 height 에 0을 적으면 리스트 만큼 나오고 3이라 적으면 바나나 까지 보임 / 아래로 내리면 나머지도 다 보임
listbox.insert(1, "딸기")
listbox.insert(2, "바나나")
listbox.insert(END, "수박")
listbox.insert(END, "포도")
listbox.pack()

def btncmd():
    # # 삭제
    # listbox.delete(END) # END 를 쓰면 뒤에부터 하나씩 지워진다. 0을 쓰면 앞에부터 하나씩 지워진다.

    # # 갯수 확인
    # print("리스트에는", listbox.size(), "개가 있어요") # 리스트 안에 있는 것들의 개수를 보여줌

    # 항목 확인
    print("1번째부터 3번째까지의 항목 : ", listbox.get(0,2))

    # 선택된 항목 확인 (위치로 반환-숫자)
    # print("선택된 항목 : ", listbox.curselection())


btn = Button(root, text="클릭", command=btncmd)
btn.pack()


root.mainloop()