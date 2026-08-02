from tkinter import ttk
from constants import HIRAGANA_TABLE
from audio import play_audio

class StudyMode:
    def __init__(self, app):
        self.app = app
        self.app.clear()
        self.build()

    def build(self):
        frame = self.app.frame
        ttk.Label(frame, text="📖 Study Mode", font=("Arial", 18)).pack(pady=8)

        grid_frame = ttk.Frame(frame)
        grid_frame.pack(pady=10)

        # Cài đặt số cột (thay đổi tùy thích)
        columns = 5

        # Đưa dữ liệu vào dạng list để iterate theo index
        items = list(HIRAGANA_TABLE.items())

        for i, (kana, romaji) in enumerate(items):
            r = i // columns     # dòng
            c = i % columns      # cột

            btn = ttk.Button(
                grid_frame,
                text=f"{kana}\n({romaji})",
                command=lambda k=kana: play_audio(k),
                width=8
            )
            btn.grid(row=r, column=c, padx=6, pady=6, ipadx=4, ipady=4)

        # Nút quay lại
        ttk.Button(frame, text="⬅ Back", command=self.app.build_menu).pack(pady=10)
