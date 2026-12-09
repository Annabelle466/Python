from pathlib import Path
import tkinter as tk
import pygame

pygame.mixer.init()

SOUNDS_DIR = Path(__file__).parent / "sounds"
SOUNDS_DIR.mkdir(exist_ok=True)


def get_sound_files():
    return sorted(
        list(SOUNDS_DIR.glob("*.wav")) + list(SOUNDS_DIR.glob("*.mp3"))
    )


def play_sound(path: Path):
    pygame.mixer.Sound(str(path)).play()


def stop_all():
    pygame.mixer.stop()


def build_ui():
    root = tk.Tk()
    root.title("Python Soundboard")
    root.geometry("360x300")

    files = get_sound_files()
    if not files:
        tk.Label(
            root,
            text="Add .wav or .mp3 files to the 'sounds' folder and restart.",
            wraplength=320,
            pady=20,
        ).pack()
    else:
        for idx, sound_path in enumerate(files):
            label = sound_path.stem
            if idx < 9:
                key = str(idx + 1)
                root.bind(key, lambda event, p=sound_path: play_sound(p))
                label = f"[{key}] {label}"

            tk.Button(
                root,
                text=label,
                command=lambda p=sound_path: play_sound(p),
                width=28,
                pady=6,
            ).pack(pady=4)

    tk.Button(
        root,
        text="Stop All",
        command=stop_all,
        width=28,
        pady=6,
    ).pack(pady=(12, 4))

    root.mainloop()


if __name__ == "__main__":
    build_ui()
