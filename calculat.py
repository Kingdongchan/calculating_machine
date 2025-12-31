import tkinter as tk
#버튼 만드는 class
class button:
    def __init__(self, _text, _padx, _pady, _row, _column):
        self._text = _text
        self._padx = _padx
        self._pady = _pady
        self._row = _row
        self._column =_column
    
    def button_maker(self):
        btn = tk.Button(root, text=self._text, padx=self._padx, pady=self._pady, command=lambda:insert_button(self._text))
        btn.grid(row=self._row, column=self._column)

#버튼을 누르면 입력창에 작성되게 하기
def insert_button(value):
    entry.config(state="normal") 

    if value == "Del":
        entry.delete(0, tk.END)
    #등호는 아직 기능을 넣지 않음
    elif value == "=":
        pass
    else:
        entry.insert(tk.END, value)

    entry.config(state="readonly")

#계산 함수만들기
def calculating (value):
    sum = entry.get()
    # = 버튼을 누르면 계산이 되고 나머지 버튼은 눌러도 무반응이여야 함
    if value =="=":
        result = eval(sum)
        
        entry.config(state="normal")
        entry.delete(0, tk.END)
        entry.insert(0, result)
        entry.config(state="readonly")
    
    else:
        pass

root = tk.Tk()
root.title("계산기")

#입력창 생성
#입력창은 평소에 아무도 못 작성하게 만들어야 하지만 복사는 할 수 있어야 함 -> readonly
entry = tk.Entry(root, state="readonly")
entry.grid(row=0, column=0, columnspan=4)

#버튼들 배열하기
button_type = [
    "1", "2", "3", "+",
    "4", "5", "6", "-",
    "7", "8", "9", "*",
    "Del", "0", "=", "%"
]

for j in button_type:
    
    continue

# 버튼들을 하나씩 호출 한 뒤 버튼 만들기
for i in range(len(button_type)):
    
    #나머지를 이용 
    row_num = (i // 4) + 1
    #몫을 이용
    col_num = i % 4
    btn_ = button(button_type[i], 5, 5, row_num, col_num)
    btn_.button_maker()


root.mainloop()