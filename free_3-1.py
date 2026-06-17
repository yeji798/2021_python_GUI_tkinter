import tkinter.messagebox as msgbox
from tkinter import *

root = Tk()
root.title("메뉴판")
root.geometry("780x700+400+100")
root.resizable(False, False)

d1 = PhotoImage(file="gui_basic/img/참치마요.png")
d2 = PhotoImage(file="gui_basic/img/와사비.png")
d3 = PhotoImage(file="gui_basic/img/새우롤.png")
d4 = PhotoImage(file="gui_basic/img/스팸.png")
d5 = PhotoImage(file="gui_basic/img/치츠.png")

d6 = PhotoImage(file="gui_basic/img/떡만둣국.png")
d7 = PhotoImage(file="gui_basic/img/라면.png")
d8 = PhotoImage(file="gui_basic/img/라볶이.png")
d9 = PhotoImage(file="gui_basic/img/새우튀김우동.png")
d10 = PhotoImage(file="gui_basic/img/쌀떡볶이.png")

# frame = Frame(root)
# frame.pack()

# scrollbar = Scrollbar(frame)
# scrollbar.grid(row=3, column=2)

listbox = Listbox(root, selectmode="single", height=10)#, yscrollcommand=scrollbar.set)
listbox.grid(row=3, column=2)

# scrollbar.config(command=listbox.yview)

def b1_c():
    listbox.insert(END, "참치마요김밥      2000원")

def b2_c():
    listbox.insert(END, "크래미와사비김밥 2000원")

def b3_c():
    listbox.insert(END, "새우롤김밥         2500원")

def b4_c():
    listbox.insert(END, "스팸김밥            2000원")

def b5_c():
    listbox.insert(END, "체다치즈김밥      2000원")

def b6_c():
    listbox.insert(END, "떡만두국            4000원")

def b7_c():
    listbox.insert(END, "라면                  2000원")

def b8_c():
    listbox.insert(END, "라볶이               3500원")

def b9_c():
    listbox.insert(END, "왕새우튀김우동   3000원")

def b10_c():
    listbox.insert(END, "쌀떡볶이            3000원")

b1 = Button(root, width=150, height=210, image=d1, command=b1_c)
b2 = Button(root, width=150, height=210, image=d2, command=b2_c)
b3 = Button(root, width=150, height=210, image=d3, command=b3_c)
b4 = Button(root, width=150, height=210, image=d4, command=b4_c)
b5 = Button(root, width=150, height=210, image=d5, command=b5_c)

b1.grid(row=1, column=0)
b2.grid(row=1, column=1)
b3.grid(row=1, column=2)
b4.grid(row=1, column=3)
b5.grid(row=1, column=4)

def km():
    b1 = Button(root, width=150, height=210, image=d1, command=b1_c)
    b2 = Button(root, width=150, height=210, image=d2, command=b2_c)
    b3 = Button(root, width=150, height=210, image=d3, command=b3_c)
    b4 = Button(root, width=150, height=210, image=d4, command=b4_c)
    b5 = Button(root, width=150, height=210, image=d5, command=b5_c)

    b1.grid(row=1, column=0)
    b2.grid(row=1, column=1)
    b3.grid(row=1, column=2)
    b4.grid(row=1, column=3)
    b5.grid(row=1, column=4)

button = Button(root, text="김밥", width=8, height=3, command=km)
button.grid(row=0, column=1)

def bm():
    b6 = Button(root, width=150, height=210, image=d6, command=b6_c)
    b7 = Button(root, width=150, height=210, image=d7, command=b7_c)
    b8 = Button(root, width=150, height=210, image=d8, command=b8_c)
    b9 = Button(root, width=150, height=210, image=d9, command=b9_c)
    b10 = Button(root, width=150, height=210, image=d10, command=b10_c)

    b6.grid(row=1, column=0)
    b7.grid(row=1, column=1)
    b8.grid(row=1, column=2)
    b9.grid(row=1, column=3)
    b10.grid(row=1, column=4)

button1 = Button(root, text="분식", width=8, height=3, command=bm)
button1.grid(row=0, column=3)

label = Label(root, text="취소하시려면 취소하고 싶은 \n항목을 선택하고 취소를 \n누르세요")
label.grid(row=3, column=1)

label = Label(root, text="메뉴")
label.grid(row=0, column=2)

def dele():
    try:
        listbox.delete(listbox.curselection())
    except Exception as err:
        msgbox.showerror("에러", "취소하고 싶은 것을 선택해주세요")

button2 = Button(root, text="취소", width=8, height=3, command=dele)
button2.grid(row=3, column=3)

m = []
money = 0

def ball():
    a = list(listbox.get(0,END))
    d = listbox.size()
    # print(a)
    # print(d)
    count = 0
    c = 0
    g = 1
    if d == 0:
        msgbox.showerror("에러", "주문하고 싶은 것을 선택해주세요")
    else:
        try:
            while True:
                h = "a{0}".format(g)
                h = a[c]
                k = h[:h.index(" ")]
                m.append(k)
                # print(k)
                # print(m)
                g += 1
                c += 1
        except IndexError:
            pass
        print(m)
        global money
        k1 = m.count("참치마요김밥")
        money += (k1 * 2000)
        k2 = m.count("크래미와사비김밥")
        money += (k2 * 2000)
        k3 = m.count("새우롤김밥")
        money += (k3 * 2500)
        k4 = m.count("스팸김밥")
        money += (k4 * 2000)
        k5 = m.count("체다치즈김밥")
        money += (k5 * 2000)
        k6 = m.count("떡만두국")
        money += (k6 * 4000)
        k7 = m.count("라면")
        money += (k7 * 2000)
        k8 = m.count("라볶이")
        money += (k8 * 3500)
        k9 = m.count("왕새우튀김우동")
        money += (k9 * 3000)
        k10 = m.count("쌀떡볶이")
        money += (k10 * 3000)
        print(money)
        response = msgbox.askokcancel("확인", "주문하신 음식은 {0}입니다. 금액은 {1}입니다. 구매하시겠습니까?".format(m, money))
        # print(response)
        if response == 0:
            money=0
            m.clear()
        elif response == 1:
            nr = Toplevel(root)
            nr.title("결제 화면")
            nr.geometry("500x400+500+200")
            nr.resizable(False, False)

            Label(nr, text="결제 방법을 선택해주세요\n총 {0}원".format(money)).pack()

            def cardbutton():
                msgbox.showinfo("완료", "결제가 완료되었습니다.")
                money=0
                m.clear()
                listbox.delete(0, END)
                # nr.quit()
                nr.withdraw()
            
            def paperbutton():
                msgbox.showinfo("완료", "결제가 완료되었습니다.")
                money=0
                m.clear()
                listbox.delete(0, END)
                # nr.quit()
                nr.withdraw()
            money=0
            
            card = Button(nr, text="카드결제", width=10, height=3, command=cardbutton)
            paper = Button(nr, text="현금결제", width=10, height=3, command=paperbutton)
            card.pack()
            paper.pack()

            nr.mainloop()
            
button3 = Button(root, text="주문하기", width=8, height=3, command=ball)
button3.grid(row=3, column=4)


root.mainloop()