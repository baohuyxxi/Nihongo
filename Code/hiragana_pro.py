#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Hiragana Trainer PRO - Tkinter + ttkbootstrap
Sửa lỗi tương thích: hỗ trợ cả ttkbootstrap dùng tham số `theme` hoặc `themename`.
"""
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import ttkbootstrap as tb
import random, json, os, time, threading
from pathlib import Path

# Try to import pygame for audio; if missing, audio will be disabled.
AUDIO_AVAILABLE = True
try:
    import pygame
    pygame.mixer.init()
except Exception as e:
    AUDIO_AVAILABLE = False

BASE_DIR = Path(__file__).parent
AUDIO_DIR = BASE_DIR / "audio"
GIF_DIR = BASE_DIR / "gif"
MISTAKES_FILE = BASE_DIR / "mistakes.json"

# Minimal hiragana map for romaji answers (extendable)
HIRAGANA = {
    "あ":"a","い":"i","う":"u","え":"e","お":"o",
    "か":"ka","き":"ki","く":"ku","け":"ke","こ":"ko",
    "さ":"sa","し":"shi","す":"su","せ":"se","そ":"so",
    "た":"ta","ち":"chi","つ":"tsu","て":"te","と":"to",
    "な":"na","に":"ni","ぬ":"nu","ね":"ne","の":"no",
    "は":"ha","ひ":"hi","ふ":"fu","へ":"he","ほ":"ho",
    "ま":"ma","み":"mi","む":"mu","め":"me","も":"mo",
    "や":"ya","ゆ":"yu","よ":"yo",
    "ら":"ra","り":"ri","る":"ru","れ":"re","ろ":"ro",
    "わ":"wa","を":"wo","ん":"n",
    "が":"ga","ぎ":"gi","ぐ":"gu","げ":"ge","ご":"go",
    "ざ":"za","じ":"ji","ず":"zu","ぜ":"ze","ぞ":"zo",
    "だ":"da","ぢ":"ji","づ":"zu","で":"de","ど":"do",
    "ば":"ba","び":"bi","ぶ":"bu","べ":"be","ぼ":"bo",
    "ぱ":"pa","ぴ":"pi","ぷ":"pu","ぺ":"pe","ぽ":"po",
    "きゃ":"kya","きゅ":"kyu","きょ":"kyo",
    "しゃ":"sha","しゅ":"shu","しょ":"sho",
    "ちゃ":"cha","ちゅ":"chu","ちょ":"cho",
    "にゃ":"nya","にゅ":"nyu","にょ":"nyo",
    "ひゃ":"hya","ひゅ":"hyu","ひょ":"hyo",
    "みゃ":"mya","みゅ":"myu","みょ":"myo",
    "りゃ":"rya","りゅ":"ryu","りょ":"ryo",
    "ぎゃ":"gya","ぎゅ":"gyu","ぎょ":"gyo",
    "じゃ":"ja","じゅ":"ju","じょ":"jo",
    "びゃ":"bya","びゅ":"byu","びょ":"byo",
    "ぴゃ":"pya","ぴゅ":"pyu","ぴょ":"pyo",
}

# helper: save mistakes
def load_mistakes():
    if MISTAKES_FILE.exists():
        try:
            return json.loads(MISTAKES_FILE.read_text(encoding='utf-8'))
        except:
            return []
    return []

def save_mistakes(mistakes):
    MISTAKES_FILE.write_text(json.dumps(mistakes, ensure_ascii=False, indent=2), encoding='utf-8')

# audio play
def play_audio_for(kana):
    if not AUDIO_AVAILABLE:
        return
    # try wav then mp3
    candidates = [AUDIO_DIR / f"{kana}.wav", AUDIO_DIR / f"{kana}.mp3"]
    for c in candidates:
        if c.exists():
            try:
                pygame.mixer.music.load(str(c))
                pygame.mixer.music.play()
            except Exception as e:
                print("Audio play error:", e)
            return

def create_style_with_fallback(preferred_theme="flatly"):
    """
    Tạo Style cho ttkbootstrap theo cả 2 cách:
    - Thử tb.Style(theme=...)
    - Nếu lỗi TypeError thì thử tb.Style(themename=...)
    """
    try:
        # ưu tiên cú pháp mới
        style = tb.Style(theme=preferred_theme)
        return style
    except TypeError:
        try:
            style = tb.Style(themename=preferred_theme)
            return style
        except Exception as e:
            # fallback: chỉ tạo Style mặc định
            try:
                return tb.Style()
            except Exception:
                return None
    except Exception:
        try:
            return tb.Style()
        except Exception:
            return None

def create_window_with_fallback(preferred_theme="flatly", **kwargs):
    """
    Tạo tb.Window theo 2 cách: theme=... hoặc themename=...
    Trả về instance Window.
    """
    try:
        return tb.Window(theme=preferred_theme, **kwargs)
    except TypeError:
        try:
            return tb.Window(themename=preferred_theme, **kwargs)
        except Exception:
            # fallback - gọi không truyền theme
            return tb.Window(**kwargs)
    except Exception:
        return tb.Window(**kwargs)

class HiraganaApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Hiragana Trainer PRO")
        # tạo style với fallback để tránh lỗi TypeError trên các phiên bản cũ
        self.style = create_style_with_fallback("flatly")
        self.frame_main = ttk.Frame(root, padding=12)
        self.frame_main.pack(fill="both", expand=True)
        self.current_kana = None
        self.mistakes = load_mistakes()
        self.timer_thread = None
        self.remaining = 0
        self.timer_running = False
        self.build_main_menu()

    def build_main_menu(self):
        for w in self.frame_main.winfo_children(): w.destroy()
        ttk.Label(self.frame_main, text="Hiragana Trainer PRO", font=("Helvetica", 20)).pack(pady=10)
        ttk.Button(self.frame_main, text="📖 Study - Xem bảng", command=self.study_mode).pack(fill='x', pady=6)
        ttk.Button(self.frame_main, text="✏️ Quiz - Gõ đáp án", command=self.quiz_mode_prompt).pack(fill='x', pady=6)
        ttk.Button(self.frame_main, text="🎯 Quiz - Trắc nghiệm", command=self.mcq_mode_prompt).pack(fill='x', pady=6)
        ttk.Button(self.frame_main, text="✍️ Writing practice", command=self.writing_mode).pack(fill='x', pady=6)
        ttk.Button(self.frame_main, text="🔁 Ôn lỗi sai", command=self.review_mistakes).pack(fill='x', pady=6)
        ttk.Button(self.frame_main, text="⚙️ Cài đặt / Asset", command=self.open_asset_folder).pack(fill='x', pady=6)
        ttk.Separator(self.frame_main).pack(fill='x', pady=8)
        ttk.Label(self.frame_main, text="Nhấn Enter để nộp câu trả lời khi ở Quiz.", foreground="gray").pack()

    def open_asset_folder(self):
        # show path and let user open folder
        messagebox.showinfo("Asset folder", f"Thư mục audio: {AUDIO_DIR}\nThư mục gif: {GIF_DIR}\n\nThay file WAV/MP3 và GIF bằng file thực tế (tên file: <kana>.wav và <kana>.gif).")

    def study_mode(self):
        for w in self.frame_main.winfo_children(): w.destroy()
        ttk.Label(self.frame_main, text="📖 Study - Bảng Hiragana", font=("Helvetica", 18)).pack(pady=8)
        canvas = tk.Canvas(self.frame_main)
        canvas.pack(side="left", fill="both", expand=True)
        scr = ttk.Scrollbar(self.frame_main, orient="vertical", command=canvas.yview)
        scr.pack(side="right", fill="y")
        canvas.configure(yscrollcommand=scr.set)
        inner = ttk.Frame(canvas)
        canvas.create_window((0,0), window=inner, anchor='nw')
        # grid of kana
        cols = 6
        row = 0
        col = 0
        for kana, romaji in sorted(HIRAGANA.items()):
            btn = ttk.Button(inner, text=f"{kana}\n({romaji})", width=10)
            btn.grid(row=row, column=col, padx=6, pady=6)
            btn.configure(command=lambda k=kana: play_audio_for(k))
            col += 1
            if col >= cols:
                col = 0
                row += 1
        inner.update_idletasks()
        canvas.config(scrollregion=canvas.bbox("all"))
        ttk.Button(self.frame_main, text="🔙 Quay lại", command=self.build_main_menu).pack(pady=8)

    # ---- Quiz (typed answer) with timer and enter key ----
    def quiz_mode_prompt(self):
        # prompt for number of questions and timer
        d = tk.Toplevel(self.root)
        d.title("Quiz settings")
        ttk.Label(d, text="Số câu (mặc định 20):").pack(padx=8, pady=4)
        num_var = tk.IntVar(value=20)
        ttk.Entry(d, textvariable=num_var).pack(padx=8, pady=4)
        ttk.Label(d, text="Thời gian (giây) (0 = không đếm):").pack(padx=8, pady=4)
        time_var = tk.IntVar(value=0)
        ttk.Entry(d, textvariable=time_var).pack(padx=8, pady=4)
        def start():
            d.destroy()
            self.quiz_mode(n_questions=num_var.get(), time_limit=time_var.get())
        ttk.Button(d, text="Bắt đầu", command=start).pack(pady=6)

    def quiz_mode(self, n_questions=20, time_limit=0):
        for w in self.frame_main.winfo_children(): w.destroy()
        self.q_total = max(1, n_questions)
        self.q_done = 0
        self.q_correct = 0
        self.time_limit = int(time_limit)
        ttk.Label(self.frame_main, text="✏️ Quiz - Gõ đáp án", font=("Helvetica", 18)).pack(pady=6)
        self.kana_label = ttk.Label(self.frame_main, text="", font=("Helvetica", 72))
        self.kana_label.pack(pady=10)
        self.answer_var = tk.StringVar()
        self.answer_entry = ttk.Entry(self.frame_main, textvariable=self.answer_var, font=("Helvetica", 18))
        self.answer_entry.pack()
        self.answer_entry.bind("<Return>", lambda e: self.submit_answer())
        btn_frame = ttk.Frame(self.frame_main)
        btn_frame.pack(pady=6)
        ttk.Button(btn_frame, text="Kiểm tra (Enter)", command=self.submit_answer).pack(side="left", padx=6)
        ttk.Button(btn_frame, text="Bỏ qua", command=self.next_question).pack(side="left", padx=6)
        ttk.Button(btn_frame, text="🔙 Menu", command=self.build_main_menu).pack(side="left", padx=6)
        # timer label
        self.timer_label = ttk.Label(self.frame_main, text="")
        self.timer_label.pack()
        # score label
        self.score_label = ttk.Label(self.frame_main, text="")
        self.score_label.pack()
        # start
        self.questions = list(HIRAGANA.items())
        random.shuffle(self.questions)
        self.questions = self.questions[:self.q_total]
        self.mist_this_round = []
        self.start_time = time.time()
        self.remaining = self.time_limit
        if self.time_limit > 0:
            self.timer_running = True
            self.timer_thread = threading.Thread(target=self._run_timer, daemon=True)
            self.timer_thread.start()
        self.next_question()

    def _run_timer(self):
        while self.timer_running and self.remaining > 0:
            mins, secs = divmod(self.remaining, 60)
            self.timer_label.config(text=f"Thời gian còn: {mins:02d}:{secs:02d}")
            time.sleep(1)
            self.remaining -= 1
        if self.timer_running and self.remaining <= 0:
            # time up
            self.timer_label.config(text="Hết giờ!")
            self.timer_running = False
            messagebox.showinfo("Hết giờ", "Hết giờ! Kết thúc quiz.")
            self.end_quiz()

    def next_question(self):
        if hasattr(self, 'questions') and self.q_done < self.q_total:
            kana, romaji = self.questions[self.q_done]
            self.current_kana = kana
            self.current_answer = romaji
            self.kana_label.config(text=kana)
            play_audio_for(kana)
            self.answer_var.set("")
            self.answer_entry.focus()
            self.q_done += 1
            self.score_label.config(text=f"Câu: {self.q_done}/{self.q_total}  - Đúng: {self.q_correct}")
        else:
            self.end_quiz()

    def submit_answer(self):
        ans = self.answer_var.get().strip().lower()
        correct = self.current_answer.lower()
        if ans == correct:
            self.q_correct += 1
        else:
            # save mistake
            self.mist_this_round.append({"kana": self.current_kana, "correct": correct, "your": ans})
            self.mistakes.append({"kana": self.current_kana, "correct": correct, "your": ans, "time": time.time()})
            save_mistakes(self.mistakes)
        self.score_label.config(text=f"Câu: {self.q_done}/{self.q_total}  - Đúng: {self.q_correct}")
        # continue
        self.next_question()

    def end_quiz(self):
        self.timer_running = False
        messagebox.showinfo("Kết thúc", f"Quiz xong!\nĐúng: {self.q_correct}/{self.q_total}")
        # offer review
        if self.mist_this_round:
            if messagebox.askyesno("Ôn lại", "Bạn có muốn ôn lại những câu sai không?"):
                self.show_review(self.mist_this_round)
        self.build_main_menu()

    # ---- MCQ mode (arrow keys + Enter) ----
    def mcq_mode_prompt(self):
        d = tk.Toplevel(self.root)
        d.title("MCQ settings")
        ttk.Label(d, text="Số câu (mặc định 15):").pack(padx=8, pady=4)
        num_var = tk.IntVar(value=15)
        ttk.Entry(d, textvariable=num_var).pack(padx=8, pady=4)
        ttk.Button(d, text="Bắt đầu", command=lambda: (d.destroy(), self.mcq_mode(num_var.get()))).pack(pady=6)

    def mcq_mode(self, n_questions=15):
        for w in self.frame_main.winfo_children(): w.destroy()
        self.q_total = max(1, n_questions)
        self.q_done = 0
        self.q_correct = 0
        ttk.Label(self.frame_main, text="🎯 Quiz Trắc nghiệm", font=("Helvetica", 18)).pack(pady=6)
        self.kana_label = ttk.Label(self.frame_main, text="", font=("Helvetica", 72))
        self.kana_label.pack(pady=10)
        self.opts_frame = ttk.Frame(self.frame_main)
        self.opts_frame.pack()
        self.opt_buttons = []
        for i in range(4):
            b = ttk.Button(self.opts_frame, text="", width=12)
            b.grid(row=i//2, column=i%2, padx=8, pady=8)
            b.configure(command=lambda idx=i: self.select_option(idx))
            self.opt_buttons.append(b)
        self.selected_idx = 0
        self.root.bind("<Left>", self._on_left)
        self.root.bind("<Right>", self._on_right)
        self.root.bind("<Up>", self._on_up)
        self.root.bind("<Down>", self._on_down)
        self.root.bind("<Return>", lambda e: self.choose_selected())
        ttk.Button(self.frame_main, text="🔙 Menu", command=self._unbind_and_menu).pack(pady=6)
        self.questions = list(HIRAGANA.items())
        random.shuffle(self.questions)
        self.questions = self.questions[:self.q_total]
        self.mist_this_round = []
        self.next_mcq_question()

    def _on_left(self, e): self.selected_idx = (self.selected_idx - 1) % 4; self._update_selection()
    def _on_right(self, e): self.selected_idx = (self.selected_idx + 1) % 4; self._update_selection()
    def _on_up(self, e): self.selected_idx = (self.selected_idx - 2) % 4; self._update_selection()
    def _on_down(self, e): self.selected_idx = (self.selected_idx + 2) % 4; self._update_selection()
    def _update_selection(self):
        for i,b in enumerate(self.opt_buttons):
            if i == self.selected_idx:
                b.state(['focus'])
            else:
                b.state(['!focus'])

    def _unbind_and_menu(self):
        self.root.unbind("<Left>"); self.root.unbind("<Right>"); self.root.unbind("<Up>"); self.root.unbind("<Down>"); self.root.unbind("<Return>")
        self.build_main_menu()

    def next_mcq_question(self):
        if self.q_done < self.q_total:
            kana, correct = self.questions[self.q_done]
            self.current_kana = kana
            self.current_answer = correct
            self.kana_label.config(text=kana)
            # build options
            opts = [correct]
            while len(opts) < 4:
                _, o = random.choice(list(HIRAGANA.items()))
                if o not in opts:
                    opts.append(o)
            random.shuffle(opts)
            for i,b in enumerate(self.opt_buttons):
                b.config(text=opts[i])
                # rebind command to chosen text
                b.configure(command=lambda t=opts[i]: self.check_mcq_choice(t))
            self.selected_idx = 0
            self._update_selection()
            play_audio_for(kana)
            self.q_done += 1
        else:
            self.end_mcq()

    def select_option(self, idx):
        # simulate selecting button via click
        text = self.opt_buttons[idx].cget("text")
        self.check_mcq_choice(text)

    def choose_selected(self):
        text = self.opt_buttons[self.selected_idx].cget("text")
        self.check_mcq_choice(text)

    def check_mcq_choice(self, chosen):
        if chosen == self.current_answer:
            self.q_correct += 1
        else:
            self.mist_this_round.append({"kana": self.current_kana, "correct": self.current_answer, "your": chosen})
            self.mistakes.append({"kana": self.current_kana, "correct": self.current_answer, "your": chosen, "time": time.time()})
            save_mistakes(self.mistakes)
        self.next_mcq_question()

    def end_mcq(self):
        messagebox.showinfo("Kết thúc", f"MCQ xong!\nĐúng: {self.q_correct}/{self.q_total}")
        if self.mist_this_round:
            if messagebox.askyesno("Ôn lại", "Bạn có muốn ôn lại những câu sai không?"):
                self.show_review(self.mist_this_round)
        self._unbind_and_menu()

    def show_review(self, mistakes):
        # simple review window
        w = tk.Toplevel(self.root)
        w.title("Review mistakes")
        for m in mistakes:
            f = ttk.Frame(w, padding=6); f.pack(fill='x')
            ttk.Label(f, text=f"{m['kana']}  →  Đúng: {m['correct']}   Bạn: {m['your']}").pack(side='left')
            ttk.Button(f, text="Nghe", command=lambda k=m['kana']: play_audio_for(k)).pack(side='right')

    # ---- Writing practice (show gif if exists) ----
    def writing_mode(self):
        for w in self.frame_main.winfo_children(): w.destroy()
        ttk.Label(self.frame_main, text="✍️ Luyện viết", font=("Helvetica", 18)).pack(pady=6)
        self.wp_kana, _ = random.choice(list(HIRAGANA.items()))
        ttk.Label(self.frame_main, text="Kana:", font=("Helvetica", 14)).pack()
        self.wp_label = ttk.Label(self.frame_main, text=self.wp_kana, font=("Helvetica",72))
        self.wp_label.pack(pady=6)
        # gif display area
        gif_path = GIF_DIR / f"{self.wp_kana}.gif"
        self.gif_label = ttk.Label(self.frame_main)
        self.gif_label.pack()
        if gif_path.exists():
            try:
                from PIL import Image, ImageTk
                im = Image.open(str(gif_path))
                frames = []
                try:
                    while True:
                        frames.append(ImageTk.PhotoImage(im.copy().convert('RGBA')))
                        im.seek(len(frames))  # next frame
                except EOFError:
                    pass
                if frames:
                    self._animate_frames(frames, 0)
            except Exception as e:
                print("GIF error:", e)
        else:
            ttk.Label(self.frame_main, text="(Không có GIF stroke-order cho ký tự này)").pack()
        ttk.Button(self.frame_main, text="Tiếp ký tự", command=self.writing_mode).pack(pady=4)
        ttk.Button(self.frame_main, text="🔙 Menu", command=self.build_main_menu).pack(pady=4)

    def _animate_frames(self, frames, idx):
        # loop GIF frames
        self.gif_label.config(image=frames[idx])
        self.root.after(120, lambda: self._animate_frames(frames, (idx+1) % len(frames)))

    def review_mistakes(self):
        self.mistakes = load_mistakes()
        if not self.mistakes:
            messagebox.showinfo("Ôn lỗi", "Chưa có lỗi nào được lưu.")
            return
        self.show_review(self.mistakes)

def main():
    # tạo cửa sổ bằng hàm fallback: hỗ trợ cả theme= và themename=
    root = create_window_with_fallback(preferred_theme="flatly", title="Hiragana Trainer PRO")
    app = HiraganaApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
