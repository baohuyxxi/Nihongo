import tkinter as tk
from tkinter import ttk

def title(frame, text):
    ttk.Label(frame, text=text, font=("Arial", 16)).pack(pady=8)
