import os
import pygame
from constants import AUDIO_DIR

# Khởi tạo mixer 1 lần
pygame.mixer.init(frequency=44100, size=-16, channels=1, buffer=512)

def play_audio(kana):
    """Phát file âm thanh theo tên kana (.wav)."""
    file = os.path.join(AUDIO_DIR, kana + ".wav")

    if not os.path.exists(file):
        return  # không có file thì bỏ qua

    try:
        sound = pygame.mixer.Sound(file)
        sound.play()   # dùng Sound → phát nhanh, không delay, không chiếm music channel
    except Exception as e:
        print("Audio error:", e)
