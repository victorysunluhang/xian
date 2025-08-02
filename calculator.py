import tkinter as tk
from tkinter import messagebox

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("简单计算器")
        self.root.geometry("400x500")  # 增加窗口尺寸
        self.root.resizable(False, False)

        # 创建显示结果的文本框
        self.result_var = tk.StringVar()
        self.result_var.set("0")
        self.display = tk.Entry(root, textvariable=self.result_var, font=('Arial', 24), 
                              justify="right", bd=10, insertwidth=4)
        self.display.grid(row=0, column=0, columnspan=4, padx=20, pady=20, sticky="nsew")

        # 当前输入的数字和操作符
        self.current_number = ""
        self.first_number = None
        self.operation = None
        self.start_new_number = True

        # 按钮布局
        buttons = [
            '7', '8', '9', '/',
            '4', '5', '6', '*',
            '1', '2', '3', '-',
            '0', '.', '=', '+'
        ]

        # 配置网格权重，使按钮能够自适应大小
        for i in range(4):
            self.root.grid_columnconfigure(i, weight=1)
        for i in range(6):
            self.root.grid_rowconfigure(i, weight=1)

        # 创建按钮
        row = 1
        col = 0
        for button in buttons:
            cmd = lambda x=button: self.button_click(x)
            btn = tk.Button(root, text=button, width=8, height=2,  # 增加按钮宽度
                     font=('Arial', 14), command=cmd)
            btn.grid(row=row, column=col, padx=5, pady=5, sticky="nsew")  # 添加间距和自适应
            col += 1
            if col > 3:
                col = 0
                row += 1

        # 添加清除按钮
        tk.Button(root, text='C', width=16, height=2,  # 增加清除按钮宽度
                 font=('Arial', 14), command=self.clear).grid(row=row, column=0, columnspan=2, padx=5, pady=5, sticky="nsew")

    def button_click(self, char):
        if char.isdigit() or char == '.':
            if self.start_new_number:
                self.current_number = char
                self.start_new_number = False
            else:
                if char == '.' and '.' in self.current_number:
                    return
                self.current_number += char
            self.result_var.set(self.current_number)

        elif char in ['+', '-', '*', '/']:
            try:
                if self.first_number is None:
                    self.first_number = float(self.current_number)
                else:
                    self.calculate()
                self.operation = char
                self.start_new_number = True
            except ValueError:
                messagebox.showerror("错误", "请输入有效的数字！")

        elif char == '=':
            self.calculate()

    def calculate(self):
        if self.first_number is not None and self.operation:
            try:
                second_number = float(self.current_number)
                if self.operation == '+':
                    result = self.first_number + second_number
                elif self.operation == '-':
                    result = self.first_number - second_number
                elif self.operation == '*':
                    result = self.first_number * second_number
                elif self.operation == '/':
                    if second_number == 0:
                        messagebox.showerror("错误", "除数不能为零！")
                        self.clear()
                        return
                    result = self.first_number / second_number

                self.result_var.set(str(result))
                self.first_number = result
                self.start_new_number = True
            except ValueError:
                messagebox.showerror("错误", "计算错误！")
                self.clear()

    def clear(self):
        self.result_var.set("0")
        self.current_number = ""
        self.first_number = None
        self.operation = None
        self.start_new_number = True

if __name__ == "__main__":
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()
