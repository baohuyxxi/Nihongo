import random
from tkinter import ttk, messagebox
from constants import HIRAGANA_TABLE
from storage import save_mistake

class MCQMode:
    def __init__(self, app):
        self.app = app
        self.app.clear()
        self.build_mode_selection()

    # ------------------------ Chọn chế độ ------------------------
    def build_mode_selection(self):
        frame = self.app.frame
        for w in frame.winfo_children():
            w.destroy()

        ttk.Label(frame, text="📚 Trắc nghiệm Hiragana", font=("Arial", 24, "bold")).pack(pady=20)

        ttk.Button(frame, text="1 Chữ Việt → Chọn Hiragana", 
                   command=lambda: self.start_quiz("viet2kana"), 
                   style="Big.TButton").pack(fill="x", pady=10)
        ttk.Button(frame, text="2 Hiragana → Chọn Chữ Việt", 
                   command=lambda: self.start_quiz("kana2viet"), 
                   style="Big.TButton").pack(fill="x", pady=10)
        ttk.Button(frame, text="⬅ Quay lại Menu", command=self.app.build_menu, style="Big.TButton").pack(pady=20)

        # Style cho nút lớn
        style = ttk.Style()
        style.configure("Big.TButton", font=("Arial", 18, "bold"), padding=10)

    # ------------------------ Bắt đầu quiz ------------------------
    def start_quiz(self, mode):
        self.mode = mode
        self.ask()

    # ------------------------ Hiển thị câu hỏi ------------------------
    def ask(self):
        frame = self.app.frame
        for w in frame.winfo_children():
            w.destroy()

        self.kana = random.choice(list(HIRAGANA_TABLE.keys()))
        self.correct = HIRAGANA_TABLE[self.kana]

        # 3 đáp án sai
        wrong = random.sample([v for v in HIRAGANA_TABLE.values() if v != self.correct], 3)
        self.options = wrong + [self.correct]
        random.shuffle(self.options)

        # Tùy chế độ
        if self.mode == "viet2kana":
            question_text = f"{self.correct}"
            answer_options = [k for k, v in HIRAGANA_TABLE.items() if v in self.options]
        else:  # kana2viet
            question_text = f"Chữ Hiragana: {self.kana}"
            answer_options = [HIRAGANA_TABLE[k] for k in HIRAGANA_TABLE if HIRAGANA_TABLE[k] in self.options]

        # Hiển thị câu hỏi
        ttk.Label(frame, text=question_text, font=("Arial", 20, "bold")).pack(pady=15)

        # Các nút đáp án to
        for opt in answer_options:
            ttk.Button(frame, text=opt, command=lambda o=opt: self.check(o), style="Option.TButton").pack(fill="x", pady=8)

        ttk.Button(frame, text="⬅ Back", command=self.build_mode_selection, style="Big.TButton").pack(pady=20)

        # Style cho đáp án
        style = ttk.Style()
        style.configure("Option.TButton", font=("Arial", 24, "bold"), padding=10)

    # ------------------------ Kiểm tra đáp án ------------------------
    def check(self, answer):
        if (self.mode == "viet2kana" and HIRAGANA_TABLE.get(answer) == self.kana) or \
           (self.mode == "kana2viet" and answer == self.correct):
            messagebox.showinfo("Correct", "✓ Chính xác!")
        else:
            messagebox.showerror("Sai", f"✗ Sai rồi!\nĐáp án: {self.correct}")
            save_mistake(self.kana)

        self.ask()
