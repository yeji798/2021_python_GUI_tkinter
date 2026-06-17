import tkinter.messagebox as msgbox
import os
from tkinter import *

root = Tk()
root.title("제목 없음 - Windows 메모장")
root.geometry("600x400+500+250")

# 열기, 저장 파일
fn="mynote.txt"

def op():
    if os.path.isfile(fn):
        with open(fn,"r", encoding="utf8") as file:
            txt.delete("1.0", END)
            txt.insert(END, file.read())
    else:
        msgbox.showerror("에러", "열 수 있는 파일이 없습니다.")

def sav():
    with open(fn,"w", encoding="utf8") as file:
        file.write(txt.get("1.0", END))
        msgbox.showinfo("알림", "저장되었습니다.")

def dele():
    txt.delete("0.1", END)
    # if mynote.txt == txt:
    #     rsp = msgbox.askyesnocancel(title=None, message="저장되지 않았습니다.\n저장 후 새 메모를 여시겠습니까?")
    #     if rsp == 1:
    #         with open(fn,"w", encoding="utf8") as file:
    #             file.write(txt.get("1.0", END))
    #             msgbox.showinfo("알림", "저장되었습니다.")
    #     elif rsp == 0:
    #         txt.delete("1.0", END)
    #     else:
    #         pass
    # else:
    #     txt.delete("0.1", END)

# 파일
menu = Menu(root)
menu_file = Menu(menu, tearoff=0)
menu_file.add_command(label="새로 만들기(N)", command=dele)
menu_file.add_command(label="새 창(W)", state="disable")
menu_file.add_command(label="열기(O)...", command=op)
menu_file.add_command(label="저장(S)", command=sav)
menu_file.add_command(label="다른 이름으로 저장(A)...", state="disable")
menu_file.add_separator()
menu_file.add_command(label="페이지 설정(U)...", state="disable")
menu_file.add_command(label="인쇄(P)...", state="disable")
menu_file.add_separator()
menu_file.add_command(label="끝내기(X)", command=root.quit)
menu.add_cascade(label="파일(F)", menu=menu_file)

# 편집, 서식, 보기, 도움말
menu_file1 = Menu(menu, tearoff=0)
menu.add_cascade(label="편집(E)", menu=menu_file1)

menu_file2 = Menu(menu, tearoff=0)
menu.add_cascade(label="서식(O)", menu=menu_file2)

menu_file3 = Menu(menu, tearoff=0)
menu.add_cascade(label="보기(V)", menu=menu_file3)

menu_file4 = Menu(menu, tearoff=0)
menu.add_cascade(label="도움말(H)", menu=menu_file4)

# 스크롤바
scrollbar = Scrollbar(root)
scrollbar.pack(side="right", fill="y")

# 본문 영역
txt = Text(root, yscrollcommand=scrollbar.set)
txt.pack(side="left", fill="both", expand=True)

scrollbar.config(command=txt.yview)

# 창 실행
root.config(menu=menu)
root.mainloop()