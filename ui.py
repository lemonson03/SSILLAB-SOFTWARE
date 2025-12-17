# ui.py
import tkinter as tk
from tkinter import filedialog, messagebox
from loader import load_csv
from plotter import plot_column

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Satellite CSV Viewer")
        self.df = None

        tk.Button(root, text="CSV 파일 열기", command=self.open_file).pack(pady=10)
        tk.Button(root, text="온도 그래프", command=self.plot_temp).pack(pady=5)

    def open_file(self):
        path = filedialog.askopenfilename(filetypes=[("CSV files","*.csv")])
        if not path:
            return
        self.df = load_csv(path)
        messagebox.showinfo("성공", "CSV 로드 완료")

    def plot_temp(self):
        if self.df is None:
            messagebox.showerror("에러", "먼저 CSV 파일을 여세요")
            return
        plot_column(self.df, "timestamp", "temperature")
