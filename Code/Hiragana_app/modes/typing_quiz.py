import random
import time
import tkinter as tk
from tkinter import ttk
from constants import HIRAGANA_TABLE
from storage import save_mistake

try:
    import winsound
    SOUND_CORRECT = lambda: winsound.Beep(900, 120)
    SOUND_WRONG   = lambda: winsound.Beep(300, 180)
except:
    from playsound import playsound
    SOUND_CORRECT = lambda: playsound("correct.mp3", block=False)
    SOUND_WRONG   = lambda: playsound("wrong.mp3", block=False)


class TypingQuiz:
    def __init__(self, app, quiz_length=46):
        self.app = app
        self.quiz_length = quiz_length
        self.score = 0
        self.total = 0
        self.history = []

        self.kana_list = list(HIRAGANA_TABLE.keys())
        random.shuffle(self.kana_list)

        self.last_kana = None
        self.start_time = None

        # <<< NEW: timer toàn bài
        self.session_start_time = time.time()

        self.build_quiz_layout()

    # ------------------------ Layout -------------------------
    def build_quiz_layout(self):
        self.app.clear()
        frame = self.app.frame
        frame.configure(background="#f7f7fa")

        # TOP
        self.top_frame = tk.Frame(frame, bg="#f7f7fa")
        self.top_frame.pack(fill='x', padx=20, pady=10)

        self.score_label = ttk.Label(
            self.top_frame,
            text=f"Điểm: {self.score}/{self.total}",
            font=("Arial", 16, "bold"),
            foreground="#333"
        )
        self.score_label.pack(side="left")

        # <<< NEW: timer đếm thời gian đã trôi qua
        self.timer_label = ttk.Label(
            self.top_frame,
            text="00:00",
            font=("Arial", 16)
        )
        self.timer_label.pack(side="right")

        # MAIN
        self.main_frame = ttk.Frame(frame)
        self.main_frame.pack(fill='both', expand=True, padx=20, pady=10)

        # RIGHT - lịch sử
        self.right_frame = ttk.LabelFrame(self.main_frame, text="Lịch sử", padding=5)
        self.right_frame.pack(side='right', fill='y', padx=(10, 0))

        self.history_text = tk.Text(self.right_frame, width=32, font=("Arial", 12))
        self.history_text.pack(fill='y', expand=True)
        self.history_text.configure(state='disabled')

        # CENTER – câu hỏi
        self.center_frame = ttk.Frame(self.main_frame)
        self.center_frame.pack(side='left', fill='both', expand=True)

        self.next_question()
        self.update_clock()

    # ------------------------ Câu hỏi -------------------------
    def next_question(self):
        for widget in self.center_frame.winfo_children():
            widget.destroy()

        self.kana = self.select_next_kana()
        self.romaji = HIRAGANA_TABLE[self.kana]

        ttk.Label(self.center_frame, text="Gõ romaji cho:", font=("Arial", 20)).pack(pady=(20, 5))
        ttk.Label(self.center_frame, text=self.kana, font=("Arial", 50, "bold"), foreground="#0055aa").pack(pady=(0, 20))

        self.entry = ttk.Entry(self.center_frame, font=("Arial", 24))
        self.entry.pack(pady=10)
        self.entry.focus()
        self.entry.bind("<Return>", lambda event: self.check_answer())

        btn_frame = ttk.Frame(self.center_frame)
        btn_frame.pack(pady=10)
        ttk.Button(btn_frame, text="OK", command=self.check_answer).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="⬅ Back", command=self.app.build_menu).pack(side='left', padx=5)

        self.start_time = time.time()
        self.update_history_display()

    def select_next_kana(self):
        if self.total >= len(self.kana_list):
            random.shuffle(self.kana_list)

        candidate = self.kana_list[self.total % len(self.kana_list)]
        if self.last_kana == candidate:
            random.shuffle(self.kana_list)
            candidate = self.kana_list[0]

        self.last_kana = candidate
        return candidate

    # ------------------------ Check answer -------------------------
    def check_answer(self):
        answer = self.entry.get().strip().lower()
        self.total += 1

        elapsed = round(time.time() - self.start_time, 2)

        if answer == self.romaji:
            self.score += 1

            if elapsed >= 5:
                result_text = f"✓ Đúng ({elapsed}s)"
                result_color = "yellow"
            else:
                result_text = f"✓ Đúng ({elapsed}s)"
                result_color = "green"

            SOUND_CORRECT()

        else:
            result_text = f"✗ Sai ({self.romaji}) ({elapsed}s)"
            result_color = "red"
            save_mistake(self.kana)
            SOUND_WRONG()

        self.history.append((self.kana, result_text, result_color, answer))
        self.score_label.config(text=f"Điểm: {self.score}/{self.total}")

        if self.total >= self.quiz_length:
            self.finish_quiz()
            return

        self.next_question()


    # ------------------------ Hiển thị lịch sử -------------------------
    def update_history_display(self):
        self.history_text.configure(state='normal')
        self.history_text.delete(1.0, tk.END)

        for kana, text, color, user_input in self.history:
            formatted = f"[{user_input}] : {kana} - {text}\n"
            self.history_text.insert(tk.END, formatted, color)

        self.history_text.tag_config("red", foreground="red")
        self.history_text.tag_config("green", foreground="green")
        self.history_text.tag_config("yellow", foreground="orange")  # cảnh báo chậm

        self.history_text.see(tk.END)
        self.history_text.configure(state='disabled')


    # ------------------------ Timer -------------------------
    def update_clock(self):
        elapsed = int(time.time() - self.session_start_time)
        minutes = elapsed // 60
        seconds = elapsed % 60
        self.timer_label.config(text=f"{minutes:02}:{seconds:02}")
        self.timer_label.after(1000, self.update_clock)

    # ------------------------ Kết thúc -------------------------
    def finish_quiz(self):
        for widget in self.center_frame.winfo_children():
            widget.destroy()

        # Tính số câu đúng, sai, chậm
        correct = 0
        wrong = []
        slow = []

        for kana, text, color, user_input in self.history:
            if "✗" in text:
                wrong.append(f"{kana} (you: {user_input}, correct: {HIRAGANA_TABLE[kana]})")
            elif color == "yellow":
                slow.append(f"{kana} (you: {user_input}, {text})")
            else:
                correct += 1

        total_time = round(time.time() - self.session_start_time, 2)

        ttk.Label(self.center_frame, text="Hoàn thành!", font=("Arial", 26, "bold")).pack(pady=10)
        ttk.Label(self.center_frame, text=f"Điểm cuối: {self.score}/{self.total}", font=("Arial", 20)).pack(pady=5)
        ttk.Label(self.center_frame, text=f"Tổng thời gian: {total_time}s", font=("Arial", 16)).pack(pady=2)
        ttk.Label(self.center_frame, text=f"Số câu đúng: {correct}", font=("Arial", 16), foreground="green").pack(pady=2)
        ttk.Label(self.center_frame, text=f"Số câu sai: {len(wrong)}", font=("Arial", 16), foreground="red").pack(pady=2)
        ttk.Label(self.center_frame, text=f"Số câu chậm: {len(slow)}", font=("Arial", 16), foreground="orange").pack(pady=2)

        # Frame có scroll cho chữ sai/chậm
        if wrong or slow:
            scroll_frame = tk.Frame(self.center_frame)
            scroll_frame.pack(fill='both', expand=True, pady=5)

            canvas = tk.Canvas(scroll_frame)
            scrollbar = ttk.Scrollbar(scroll_frame, orient="vertical", command=canvas.yview)
            scrollable_frame = tk.Frame(canvas)

            scrollable_frame.bind(
                "<Configure>",
                lambda e: canvas.configure(
                    scrollregion=canvas.bbox("all")
                )
            )

            canvas.create_window((0, 0), window=scrollable_frame, anchor="n")
            canvas.configure(yscrollcommand=scrollbar.set)

            canvas.pack(side="left", fill="both", expand=True)
            scrollbar.pack(side="right", fill="y")

            # Các chữ sai
            if wrong:
                ttk.Label(scrollable_frame, text="Các chữ sai:", font=("Arial", 14, "bold"), foreground="red").pack(pady=(5,0))
                for w in wrong:
                    lbl = ttk.Label(scrollable_frame, text=w, font=("Arial", 12), foreground="red", anchor="center", justify="center")
                    lbl.pack(fill='x', pady=1)

            # Các chữ chậm
            if slow:
                ttk.Label(scrollable_frame, text="Các chữ trả lời chậm:", font=("Arial", 14, "bold"), foreground="orange").pack(pady=(5,0))
                for s in slow:
                    lbl = ttk.Label(scrollable_frame, text=s, font=("Arial", 12), foreground="orange", anchor="center", justify="center")
                    lbl.pack(fill='x', pady=1)

        ttk.Button(self.center_frame, text="⬅ Quay lại Menu", command=self.app.build_menu).pack(pady=10)
