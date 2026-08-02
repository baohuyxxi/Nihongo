import tkinter as tk
from tkinter import messagebox
import random

# ===== DATA =====
HIRAGANA = {
    "あ": "a", "い": "i", "う": "u", "え": "e", "お": "o",
    "か": "ka", "き": "ki", "く": "ku", "け": "ke", "こ": "ko",
    "さ": "sa", "し": "shi", "す": "su", "せ": "se", "そ": "so",
    "た": "ta", "ち": "chi","つ": "tsu", "て": "te", "と": "to",
    "な": "na", "に": "ni", "ぬ": "nu", "ね": "ne", "の": "no",
    "は": "ha", "ひ": "hi", "ふ": "fu", "へ": "he", "ほ": "ho",
    "ま": "ma", "み": "mi", "む": "mu", "め": "me", "も": "mo",
    "や": "ya", "ゆ": "yu", "よ": "yo",
    "ら": "ra", "り": "ri", "る": "ru", "れ": "re", "ろ": "ro",
    "わ": "wa", "を": "wo", "ん": "n"
}

# ----- Helper -----
def rand_kana():
    return random.choice(list(HIRAGANA.items()))

# ===== GUI APP =====
class HiraganaApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Hiragana Trainer")
        self.root.geometry("800x800")

        self.current_kana = None

        # ===== MAIN MENU =====
        self.menu_frame = tk.Frame(root)
        self.menu_frame.pack(pady=30)

        tk.Label(self.menu_frame, text="Hiragana Trainer", font=("Arial", 24)).pack(pady=20)

        tk.Button(self.menu_frame, text="📖 Học bảng chữ", font=("Arial", 14),
                  width=20, command=self.study_mode).pack(pady=10)

        tk.Button(self.menu_frame, text="✏️ Quiz – Điền đáp án", font=("Arial", 14),
                  width=20, command=self.quiz_mode).pack(pady=10)

        tk.Button(self.menu_frame, text="🎯 Quiz – Trắc nghiệm", font=("Arial", 14),
                  width=20, command=self.multiple_choice_mode).pack(pady=10)

    # ===== STUDY MODE =====
    def study_mode(self):
        self.clear_screen()

        frame = tk.Frame(self.root)
        frame.pack(pady=10)

        tk.Label(frame, text="📖 Bảng Hiragana", font=("Arial", 20)).grid(row=0, column=0, columnspan=5, pady=10)

        row = 1
        col = 0
        for kana, romaji in HIRAGANA.items():
            tk.Label(frame, text=f"{kana}\n({romaji})", font=("Arial", 16), borderwidth=1, relief="solid",
                     width=6, height=3).grid(row=row, column=col, padx=5, pady=5)
            col += 1
            if col == 5:
                col = 0
                row += 1

        tk.Button(self.root, text="🔙 Quay lại", font=("Arial", 14),
                  command=self.back_to_menu).pack(pady=10)

    # ===== QUIZ TYPE ANSWER =====
    def quiz_mode(self):
        self.clear_screen()

        self.current_kana, self.current_answer = rand_kana()

        tk.Label(self.root, text="✏️ Quiz – Gõ cách đọc", font=("Arial", 20)).pack(pady=10)
        tk.Label(self.root, text="Chữ:", font=("Arial", 14)).pack()

        self.kana_label = tk.Label(self.root, text=self.current_kana, font=("Arial", 60))
        self.kana_label.pack(pady=10)

        self.answer_entry = tk.Entry(self.root, font=("Arial", 20), justify="center")
        self.answer_entry.pack(pady=10)

        tk.Button(self.root, text="Kiểm tra", font=("Arial", 14), command=self.check_quiz).pack(pady=5)
        tk.Button(self.root, text="🔙 Quay lại", font=("Arial", 14), command=self.back_to_menu).pack(pady=5)

    def check_quiz(self):
        user = self.answer_entry.get().strip().lower()
        if user == self.current_answer:
            messagebox.showinfo("Đúng!", "Giỏi quá 🎉")
        else:
            messagebox.showerror("Sai rồi", f"Đáp án đúng là: {self.current_answer}")

        self.quiz_mode()

    # ===== MULTIPLE CHOICE MODE =====
    def multiple_choice_mode(self):
        self.clear_screen()

        self.current_kana, self.current_answer = rand_kana()

        tk.Label(self.root, text="🎯 Quiz trắc nghiệm", font=("Arial", 20)).pack(pady=10)
        tk.Label(self.root, text=self.current_kana, font=("Arial", 60)).pack(pady=10)

        options = [self.current_answer]
        while len(options) < 4:
            _, ans = rand_kana()
            if ans not in options:
                options.append(ans)

        random.shuffle(options)

        for opt in options:
            b = tk.Button(self.root, text=opt, font=("Arial", 16),
                          width=10, command=lambda o=opt: self.check_mcq(o))
            b.pack(pady=5)

        tk.Button(self.root, text="🔙 Quay lại", font=("Arial", 14),
                  command=self.back_to_menu).pack(pady=10)

    def check_mcq(self, chosen):
        if chosen == self.current_answer:
            messagebox.showinfo("Đúng!", "Bạn chọn đúng 🎉")
        else:
            messagebox.showerror("Sai rồi", f"Đáp án đúng là {self.current_answer}")

        self.multiple_choice_mode()

    # ===== UTIL =====
    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def back_to_menu(self):
        self.clear_screen()
        self.__init__(self.root)

# ===== RUN APP =====
root = tk.Tk()
app = HiraganaApp(root)
root.mainloop()
