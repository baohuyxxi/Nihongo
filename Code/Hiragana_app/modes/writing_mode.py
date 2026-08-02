import random
from tkinter import ttk, messagebox
from constants import HIRAGANA_TABLE
from storage import save_mistake

class WritingPractice:
    def __init__(self, app):
        self.app = app
        self.ask()

    def ask(self):
        self.app.clear()
        frame = self.app.frame

        self.kana = random.choice(list(HIRAGANA_TABLE.keys()))
        self.romaji = HIRAGANA_TABLE[self.kana]

        ttk.Label(frame, text=f"Viết kana cho: {self.romaji}", font=("Arial", 18)).pack(pady=8)

        self.entry = ttk.Entry(frame, font=("Arial", 14))
        self.entry.pack()
        self.entry.focus()

        ttk.Button(frame, text="OK", command=self.check).pack(pady=6)
        ttk.Button(frame, text="⬅ Back", command=self.app.build_menu).pack(pady=6)

    def check(self):
        if self.entry.get().strip() == self.kana:
            messagebox.showinfo("Correct", "✓ Đúng!")
        else:
            messagebox.showerror("Sai", f"✗ Sai!\nĐáp án: {self.kana}")
            save_mistake(self.kana)

        self.ask()
