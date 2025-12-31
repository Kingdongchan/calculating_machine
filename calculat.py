import tkinter as tk
#버튼 만드는 class
class button:
    def __init__(self, _text, _row, _column, _padx, _pady):
        self._text = _text
        self._row = _row
        self._column = _column
        self._padx = _padx
        self._pady = _pady
    
    def button_maker(self):
        tk.Button(root, text=self._text, padx=self._padx, pady=self._pady).grid(row=self._row, column=self._column)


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
    "7", "8", "9", "*"
    "Delete", "0", "=", "%"
]

root.mainloop()