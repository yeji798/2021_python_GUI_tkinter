import tkinter.messagebox as msgbox
from tkinter import *

root = Tk()
root.title("python")
root.geometry("640x480+200+100")
root.resizable(False, False)


# 기차 예매 시스템
def info():
    msgbox.showinfo("알림", "정상적으로 예매가 완료되었습니다.")

def warn():
    msgbox.showwarning("경고", "해당 좌석은 매진되었습니다.")
    
def err():
    msgbox.showerror("에러", "결제 오류가 발생했습니다.")

def oc():
    msgbox.askokcancel("확인", "해당 죄석은 유아 동반석입니다. 예매하시겠습니까?")

def rc():
    msgbox.askretrycancel("재시도", "일시적인 오류입니다. 다시 시도하시겠습니까?")

def yn():
    msgbox.askyesno("확인", "해당 좌석은 역방향입니다. 예매하시겠습니까?")

def ync():
    response = msgbox.askyesnocancel(title=None, message="예매 내역이 저장되지 않았습니다.\n저장 후 프로그램을 종료하시겠습니까?")
    # 예 : 저장 후 종료
    # 아니요 : 저장을 하지 않고 종료
    # 취소 : 프로그램 종료 취소(현재 화면 유지)
    print("응답:", response) # True, False, None -> 예 1, 아니요 0, 그 외
    if response == 1:
        print("예")
    elif response == 0:
        print("아니요")
    else:
        print("취소")

Button(root, text="알림", command=info).pack()
Button(root, text="경고", command=warn).pack()
Button(root, text="에러", command=err).pack()
Button(root, text="확인 취소", command=oc).pack()
Button(root, text="재시도", command=rc).pack()
Button(root, text="예 아니요", command=yn).pack()
Button(root, text="예 아니요 취소", command=ync).pack()

root.mainloop()