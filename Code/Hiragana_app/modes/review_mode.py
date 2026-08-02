import random
from tkinter import ttk, messagebox
from constants import HIRAGANA_TABLE
from storage import load_mistakes

class ReviewMode:
    def __init__(self, app):
        self.app = app
        self.mistakes = load_mistakes()

        self.items = list(self.mistakes.keys())
        self.app.clear()

        if not self.items:
            messagebox.showinfo("Empty", "Không có lỗi để ôn lại!")
            app.build_menu()
            return

        self.ask()

    def ask(self):
        self.app.clear()
        frame = self.app.frame

        kana = random.choice(self.items)
        answer = HIRAGANA_TABLE[kana]

        ttk.Label(frame, text=f"Ôn lại lỗi: {kana}", font=("Arial", 18)).pack(pady=8)

        entry = ttk.Entry(frame, font=("Arial", 14))
        entry.pack()
        entry.focus()

        def check():
            if entry.get().strip().lower() == answer:
                messagebox.showinfo("Correct", "✓ Chính xác!")
            else:
                messagebox.showerror("Sai", f"✗ Sai!\nĐáp án: {answer}")

            self.ask()

        ttk.Button(frame, text="OK", command=check).pack(pady=6)
        ttk.Button(frame, text="⬅ Back", command=self.app.build_menu).pack(pady=6)
