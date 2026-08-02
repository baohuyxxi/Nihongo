import tkinter as tk
from tkinter import ttk
import time
import random

from constants import KATAKANA_TABLE
from storage import save_reading_session
from audio import play_audio

COLOR_NEUTRAL = "#E0E0E0"
COLOR_PASS = "#4CAF50"
COLOR_BLUE = "#2196F3"
COLOR_BACK1 = "#FFC107"
COLOR_BACK2 = "#F44336"
COLOR_TEXT = "#222222"

KANA_FONT = ("Arial", 500, "bold")


class ReadingKatakana:

    def __init__(self, app):
        self.app = app
        self.root = app.root
        self.frame = app.frame

        self.core_46 = [k for k, v in KATAKANA_TABLE.items() if v.get("type") == "core"]
        self.dakuon = [k for k, v in KATAKANA_TABLE.items() if v.get("type") == "dakuon"]
        self.yoon = [k for k, v in KATAKANA_TABLE.items() if v.get("type") == "yoon"]

        self.kana_list = []
        self.build_select_screen()

    def build_select_screen(self):
        self.app.clear()
        f = self.frame

        ttk.Label(f, text="Chọn dạng chữ Katakana", font=("Arial", 24, "bold")).pack(pady=20)

        box = ttk.Frame(f)
        box.pack(pady=10)

        self.var_core = tk.BooleanVar(value=True)
        self.var_daku = tk.BooleanVar(value=True)
        self.var_yoon = tk.BooleanVar(value=True)

        ttk.Checkbutton(box, text="Chữ nền tảng (46)", variable=self.var_core).pack(anchor="w", pady=4)
        ttk.Checkbutton(box, text="Biến âm", variable=self.var_daku).pack(anchor="w", pady=4)
        ttk.Checkbutton(box, text="Ảo âm", variable=self.var_yoon).pack(anchor="w", pady=4)

        ttk.Button(f, text="Bắt đầu luyện", command=self.start)\
            .pack(pady=20)

        ttk.Button(f, text="⬅ Quay lại Menu", command=self.finish_and_back).pack(pady=8)

    def start(self):
        self.kana_list = []
        if self.var_core.get():
            self.kana_list += self.core_46
        if self.var_daku.get():
            self.kana_list += self.dakuon
        if self.var_yoon.get():
            self.kana_list += self.yoon

        if not self.kana_list:
            tk.messagebox.showerror("Lỗi", "Bạn phải chọn ít nhất 1 dạng chữ!")
            return

        random.shuffle(self.kana_list)

        self._init_state()
        self.build_ui()

    def _init_state(self):
        self.index = 0
        self.auto_mode = False
        self.auto_delay = 2000
        self.auto_job = None

        self.visit_count = {k: 0 for k in self.kana_list}
        self.back_count = {k: 0 for k in self.kana_list}
        self.session_records = []

        self.last_shown_time = None

    def build_ui(self):
        self.app.clear()
        f = self.frame

        main_frame = ttk.Frame(f)
        main_frame.pack(fill="both", expand=True, padx=10, pady=10)

        content_frame = ttk.Frame(main_frame)
        content_frame.pack(side="left", fill="both", expand=True)

        hist_frame = ttk.Frame(main_frame)
        hist_frame.pack(side="right", fill="y")

        self.hist_canvas = tk.Canvas(hist_frame, width=200, highlightthickness=0)
        self.hist_canvas.pack(side="left", fill="y")

        self.hist_scroll = ttk.Scrollbar(hist_frame, orient="vertical",
                                         command=self.hist_canvas.yview)
        self.hist_scroll.pack(side="right", fill="y")

        self.hist_canvas.configure(yscrollcommand=self.hist_scroll.set)

        self.hist_inner = ttk.Frame(self.hist_canvas)
        self.hist_canvas.create_window((0, 0), window=self.hist_inner, anchor="nw")

        self.hist_items = []
        self._build_history_widgets()

        header = ttk.Frame(content_frame)
        header.pack(fill="x", pady=(0, 10))
        ttk.Label(header, text="📢 Luyện đọc Katakana", font=("Arial", 24, "bold"))\
            .pack(side="left", padx=10)

        self.mode_frame = ttk.Frame(content_frame)
        self.mode_frame.pack(pady=8)
        ttk.Button(self.mode_frame, text="▶ Auto", command=self.choose_auto)\
            .pack(side="left", padx=8)
        ttk.Button(self.mode_frame, text="👉 Manual", command=self.choose_manual)\
            .pack(side="left", padx=8)

        self.kana_display = ttk.Label(content_frame, text="", font=KANA_FONT, foreground=COLOR_TEXT)
        self.kana_display.pack(pady=20, expand=True)

        self.controls_frame = ttk.Frame(content_frame)
        self.controls_frame.pack(pady=6)

        ttk.Button(f, text="⬅ Quay lại Menu", command=self.finish_and_back).pack(pady=8)

    # ---------------------------------------------------
    def start_reading_mode(self):
        self.kana_list = []

        if self.var_core.get():
            self.kana_list += self.core_46
        if self.var_daku.get():
            self.kana_list += self.dakuon
        if self.var_yoon.get():
            self.kana_list += self.yoon

        if not self.kana_list:
            tk.messagebox.showerror("Lỗi", "Bạn phải chọn ít nhất 1 dạng chữ!")
            return

        random.shuffle(self.kana_list)

        self._init_state()
        self.build_ui()

    # ---------------------------------------------------
    def _init_state(self):
        self.index = 0
        self.auto_mode = False
        self.auto_delay = 2000
        self.auto_job = None

        self.visit_count = {k: 0 for k in self.kana_list}
        self.back_count = {k: 0 for k in self.kana_list}
        self.session_records = []

        self.last_shown_time = None

    # ---------------------------------------------------
    # UI luyện đọc
    # ---------------------------------------------------
    def build_ui(self):
        self.app.clear()
        f = self.frame

        main_frame = ttk.Frame(f)
        main_frame.pack(fill="both", expand=True, padx=10, pady=10)

        content_frame = ttk.Frame(main_frame)
        content_frame.pack(side="left", fill="both", expand=True)

        hist_frame = ttk.Frame(main_frame)
        hist_frame.pack(side="right", fill="y")

        self.hist_canvas = tk.Canvas(hist_frame, width=200, highlightthickness=0)
        self.hist_canvas.pack(side="left", fill="y")

        self.hist_scroll = ttk.Scrollbar(hist_frame, orient="vertical",
                                         command=self.hist_canvas.yview)
        self.hist_scroll.pack(side="right", fill="y")

        self.hist_canvas.configure(yscrollcommand=self.hist_scroll.set)

        self.hist_inner = ttk.Frame(self.hist_canvas)
        self.hist_canvas.create_window((0, 0), window=self.hist_inner, anchor="nw")

        self.hist_items = []
        self._build_history_widgets()

        header = ttk.Frame(content_frame)
        header.pack(fill="x", pady=(0, 10))
        ttk.Label(header, text="📢 Luyện đọc Hiragana", font=("Arial", 24, "bold"))\
            .pack(side="left", padx=10)

        self.mode_frame = ttk.Frame(content_frame)
        self.mode_frame.pack(pady=8)
        ttk.Button(self.mode_frame, text="▶ Tự động (Auto)", command=self.choose_auto)\
            .pack(side="left", padx=8)
        ttk.Button(self.mode_frame, text="👉 Manual", command=self.choose_manual)\
            .pack(side="left", padx=8)

        self.kana_display = ttk.Label(content_frame, text="", font=KANA_FONT, foreground=COLOR_TEXT)
        self.kana_display.pack(pady=20, expand=True)

        self.controls_frame = ttk.Frame(content_frame)
        self.controls_frame.pack(pady=6)

        ttk.Button(f, text="⬅ Quay lại Menu", command=self.finish_and_back).pack(pady=8)

    # ---------------------------------------------------
    def _build_history_widgets(self):
        for i, kana in enumerate(self.kana_list):
            lbl = tk.Label(
                self.hist_inner,
                text=kana,
                width=12,
                height=2,
                bg=COLOR_NEUTRAL,
                fg=COLOR_TEXT,
                font=("Arial", 16, "bold"),
                relief="ridge",
                bd=2
            )
            lbl.grid(row=i, column=0, padx=4, pady=3)
            lbl.bind("<Button-1>", lambda e, idx=i: self.jump_to_index(idx))
            self.hist_items.append(lbl)

        self.hist_inner.update_idletasks()
        self.hist_canvas.configure(scrollregion=self.hist_canvas.bbox("all"))

    # ================== Auto Mode ==================
    def choose_auto(self):
        for w in self.controls_frame.winfo_children():
            w.destroy()

        self.auto_mode = True

        ttk.Label(self.controls_frame, text="Tốc độ (ms):").pack(side="left", padx=6)
        self.speed_var = tk.IntVar(value=self.auto_delay)

        speed_entry = ttk.Entry(self.controls_frame, textvariable=self.speed_var, width=8)
        speed_entry.pack(side="left", padx=6)
        ttk.Button(self.controls_frame, text="Update", command=self._update_speed)\
            .pack(side="left", padx=6)
        ttk.Button(self.controls_frame, text="← Back", command=self.go_back)\
            .pack(side="left", padx=12)

        self.root.bind("<Left>", lambda e: self.go_back())

        self._show_current(auto_started=True)
        self._start_auto_loop()

    def _update_speed(self):
        try:
            v = int(self.speed_var.get())
            if v < 100:
                v = 100
            self.auto_delay = v
        except:
            pass

    def _start_auto_loop(self):
        if self.auto_job:
            self.root.after_cancel(self.auto_job)
        self.auto_job = self.root.after(self.auto_delay, self._auto_step)

    def _auto_step(self):
        if self.last_shown_time is not None:
            duration = time.time() - self.last_shown_time
            self._record_time(self.index, duration)

        self.index += 1
        if self.index >= len(self.kana_list):
            random.shuffle(self.kana_list)
            self.index = 0

        self._show_current(auto_started=True)
        self._start_auto_loop()

    # ================== Manual ==================
    def choose_manual(self):
        for w in self.controls_frame.winfo_children():
            w.destroy()

        self.auto_mode = False

        ttk.Label(self.controls_frame, text="Nhấn phím bất kỳ để chuyển.")\
            .pack(side="left", padx=6)
        ttk.Button(self.controls_frame, text="← Back", command=self.go_back)\
            .pack(side="left", padx=12)

        self.root.bind("<Key>", self._on_manual_press)
        self.root.bind("<Left>", lambda e: self.go_back())

        self.last_shown_time = None
        self._show_current(auto_started=False)

    def _on_manual_press(self, event):
        if event.keysym in ("Shift_L", "Shift_R", "Control_L", "Control_R", "Alt_L", "Alt_R"):
            return

        # Ghi thời gian cho ký tự hiện tại — nhưng CHỈ khi index hợp lệ
        if self.last_shown_time is not None:
            duration = time.time() - self.last_shown_time

            if 0 <= self.index < len(self.kana_list):
                self._record_time(self.index, duration)

        # Qua ký tự tiếp theo
        self.index += 1

        # Nếu vượt giới hạn → KẾT THÚC
        if self.index >= len(self.kana_list):
            self.finish_session_and_notify()
            return

        self.last_shown_time = time.time()
        self._show_current()


    # ================== Show Kana ==================
    def _show_current(self, auto_started=False):
        if not (0 <= self.index < len(self.kana_list)):
            return

        kana = self.kana_list[self.index]
        self.kana_display.config(text=kana)

        play_audio(kana)

        if auto_started and self.visit_count[kana] == 0:
            self.visit_count[kana] += 1

        self.last_shown_time = time.time()
        self._scroll_history_to_index(self.index)

    # ================== Navigation ==================
    def go_back(self):
        if self.index <= 0:
            return

        self.index -= 1
        kana = self.kana_list[self.index]

        if self.last_shown_time is not None:
            duration = time.time() - self.last_shown_time

            # FIX lỗi IndexError khi kết thúc
            last_index = min(self.index, len(self.kana_list) - 1)
            if 0 <= last_index < len(self.kana_list):
                self._record_time(last_index, duration)

        self.back_count[kana] += 1
        self.kana_display.config(text=kana)
        play_audio(kana)

        self.last_shown_time = time.time()
        self._scroll_history_to_index(self.index)

    def jump_to_index(self, idx):
        if not (0 <= idx < len(self.kana_list)):
            return

        self.index = idx
        kana = self.kana_list[idx]

        self.kana_display.config(text=kana)
        play_audio(kana)
        self.last_shown_time = time.time()
        self._update_history_label(idx)

    # ================== History ==================
    def _record_time(self, idx, duration):
        duration = round(duration, 2)
        kana = self.kana_list[idx]

        existing = next((r for r in self.session_records if r["kana"] == kana), None)
        if existing:
            existing["time"] = duration
        else:
            self.session_records.append({"kana": kana, "time": duration})

        self._update_history_label(idx)

    def _update_history_label(self, idx):
        if not (0 <= idx < len(self.hist_items)):
            return

        lbl = self.hist_items[idx]
        record = next((r for r in self.session_records
                       if r["kana"] == self.kana_list[idx]), None)

        if record:
            t = record["time"]
            lbl.config(text=f"{self.kana_list[idx]} {t:.1f}s")

            if t < 1:
                lbl.config(bg=COLOR_PASS)
            elif t < 2:
                lbl.config(bg=COLOR_BLUE)
            elif t < 3:
                lbl.config(bg=COLOR_BACK1)
            else:
                lbl.config(bg=COLOR_BACK2)
        else:
            lbl.config(text=self.kana_list[idx], bg=COLOR_NEUTRAL)

    def _scroll_history_to_index(self, idx):
        try:
            widget = self.hist_items[idx]
            self.hist_inner.update_idletasks()
            y = widget.winfo_y()
            inner_h = max(1, self.hist_inner.winfo_height())
            frac = y / inner_h
            self.hist_canvas.yview_moveto(max(0.0, min(1.0, frac)))
        except:
            pass

    # ================== Save & Summary ==================
    def finish_session_and_notify(self):
            # Ngừng nhận phím để tránh spam
        try:
            self.root.unbind("<Key>")
            self.root.unbind("<Left>")
        except:
            pass

        # Ghi thời gian cuối nếu còn
        if self.last_shown_time is not None:
            duration = time.time() - self.last_shown_time

            last_index = min(max(self.index, 0), len(self.kana_list) - 1)
            if 0 <= last_index < len(self.kana_list):
                self._record_time(last_index, duration)

        # Lưu session
        if self.session_records:
            save_reading_session(self.session_records)

        # -------------------------
        #   TÍNH TỔNG KẾT SESSION
        # -------------------------
        total_time = sum(r["time"] for r in self.session_records)

        count_under_1 = sum(1 for r in self.session_records if r["time"] < 1)
        count_1_2 = sum(1 for r in self.session_records if 1 <= r["time"] < 2)
        count_2_3 = sum(1 for r in self.session_records if 2 <= r["time"] < 3)
        count_over_3 = sum(1 for r in self.session_records if r["time"] >= 3)

        summary_text = (
            "✔ ĐÃ LƯU BUỔI LUYỆN!\n\n"
            f"⏱ Tổng thời gian: {total_time:.1f}s\n\n"
            f"💚 <1s: {count_under_1} chữ\n"
            f"💙 1–2s: {count_1_2} chữ\n"
            f"💛 2–3s: {count_2_3} chữ\n"
            f"❤️ >3s: {count_over_3} chữ\n"
        )

        # --------------------------------------------
        #   HIỆN BẢNG KẾT QUẢ Ở GÓC TRÁI MÀN HÌNH
        # --------------------------------------------
        # tạo frame riêng để dễ style
        summary_frame = ttk.Frame(self.frame, borderwidth=2, relief="groove")
        summary_frame.place(x=10, y=10)   # 👈 xuất hiện góc trái

        ttk.Label(
            summary_frame,
            text="🎉 KẾT QUẢ 🎉",
            font=("Arial", 18, "bold"),
            foreground="#2e7d32"
        ).pack(pady=(10, 5), padx=10)

        ttk.Label(
            summary_frame,
            text=summary_text,
            font=("Arial", 12),
            justify="left"
        ).pack(pady=10, padx=10)

        ttk.Button(
            summary_frame,
            text="⬅ Về Menu",
            command=self.finish_and_back
        ).pack(pady=(0, 10))




    def finish_and_back(self):
        try:
            self.root.unbind("<Key>")
            self.root.unbind("<Left>")
        except:
            pass

        self.app.clear()
        self.app.build_menu()
