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


root.mainloop()