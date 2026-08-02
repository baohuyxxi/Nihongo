import tkinter as tk
from tkinter import ttk, messagebox

from constants import HIRAGANA_TABLE, AUDIO_DIR, GIF_DIR
from storage import load_mistakes
from modes.study_mode import StudyMode
from modes.mcq_mode import MCQMode
from modes.typing_quiz import TypingQuiz
from modes.writing_mode import WritingPractice
from modes.review_mode import ReviewMode
from modes.reading_mode import ReadingMode
from modes.reading_katakana import ReadingKatakana




class HiraganaApp:
    def __init__(self, root):
        self.root = root
        self.frame = tk.Frame(root, bg="#f7f7fa", padx=12, pady=12)
        self.frame.pack(fill="both", expand=True)
        self.mistakes = load_mistakes()
        self.build_menu()

    def clear(self):
        for w in self.frame.winfo_children():
            w.destroy()

    def build_menu(self):
        self.clear()
        # Tạo style cho nút
        style = ttk.Style()
        style.configure("Menu.TButton", font=("Arial", 24), padding=12)
        style.map("Menu.TButton",
                foreground=[('active', 'white')],
                background=[('active', '#007acc')])

        # Tiêu đề
        ttk.Label(
            self.frame, text="📚 Hiragana Trainer PRO", 
            font=("Arial", 36, "bold"), foreground="#2c3e50"
        ).pack(pady=(20, 30))

        # Buttons menu
        ttk.Button(self.frame, text="📖 Study", command=lambda: StudyMode(self), style="Menu.TButton")\
            .pack(fill="x", padx=50, pady=10)
        ttk.Button(self.frame, text="✏️ Quiz (Gõ romaji)", command=lambda: TypingQuiz(self), style="Menu.TButton")\
            .pack(fill="x", padx=50, pady=10)
        ttk.Button(self.frame, text="📢 Luyện đọc", command=lambda: ReadingMode(self), style="Menu.TButton")\
            .pack(fill="x", padx=50, pady=10)

        ttk.Button(self.frame, text="📢 Luyện đọc Katakana", command=lambda: ReadingKatakana(self),style="Menu.TButton").pack(fill="x", padx=50, pady=10)


        ttk.Button(self.frame, text="🎯 Trắc nghiệm", command=lambda: MCQMode(self), style="Menu.TButton")\
            .pack(fill="x", padx=50, pady=10)
        ttk.Button(self.frame, text="✍️ Luyện viết (gõ kana)", command=lambda: WritingPractice(self), style="Menu.TButton")\
            .pack(fill="x", padx=50, pady=10)
        ttk.Button(self.frame, text="🔁 Ôn lỗi sai", command=lambda: ReviewMode(self), style="Menu.TButton")\
            .pack(fill="x", padx=50, pady=10)

        ttk.Separator(self.frame).pack(fill="x", padx=50, pady=20)

        # Button Asset folder
        ttk.Button(self.frame, text="⚙ Asset Folder", command=self.show_asset_info, style="Menu.TButton")\
            .pack(fill="x", padx=50, pady=10)

        # Ghi chú
        ttk.Label(
            self.frame, text="Nhấn Enter để nộp câu trả lời khi đang Quiz.",
            font=("Arial", 18), foreground="gray"
        ).pack(pady=(30, 10))

    def show_asset_info(self):
        messagebox.showinfo(
            "Asset Paths",
            f"Audio: {AUDIO_DIR}\nGIFs: {GIF_DIR}\n\nĐặt file theo tên kana, ví dụ あ.wav."
        )
