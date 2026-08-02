import tkinter as tk
from app import HiraganaApp

root = tk.Tk()
root.title("Hiragana Trainer")
root.geometry("1280x720")  
app = HiraganaApp(root)
root.mainloop()
