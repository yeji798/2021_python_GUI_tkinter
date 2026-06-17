from tkinter import *

root = Tk()
root.title("python")
root.geometry("640x480+200+100")
root.resizable(False, False)

# 메뉴

def create_new_file():
    print("새 파일을 만듭니다.")

menu = Menu(root)

# File 메뉴
menu_file = Menu(menu, tearoff=0)
menu_file.add_command(label="New File", command=create_new_file)
menu_file.add_command(label="New Window")
menu_file.add_separator() # 줄 만들기 / 실행해보면 알게됨
menu_file.add_command(label="Open File...")
menu_file.add_separator()
menu_file.add_command(label="Save All", state="disable") # state="disable" 은 비활성화
menu_file.add_separator()
menu_file.add_command(label="Exit", command=root.quit) # Exit 를 누르면 창이 닫힘
menu.add_cascade(label="File", menu=menu_file)

# Edit 메뉴 (빈 값)
menu_file1 = Menu(menu, tearoff=0)
menu_file1.add_command(label="Undo")
menu_file1.add_command(label="Redo")
menu_file1.add_separator()
menu_file1.add_command(label="Cut")
menu_file1.add_command(label="Copy")
menu.add_cascade(label="Edit", menu=menu_file1) 

# Language 메뉴 추가 (radio 버튼을 통해서 택1)
menu_lang = Menu(menu, tearoff=0)
menu_lang.add_radiobutton(label="한국어")
menu_lang.add_radiobutton(label="English")
menu.add_cascade(label="Language", menu=menu_lang)

# View 메뉴
menu_view = Menu(menu, tearoff=0)
menu_view.add_checkbutton(label="Show")
menu_view.add_checkbutton(label="Make")
menu.add_cascade(label="View", menu=menu_view)

root.config(menu=menu)
root.mainloop()