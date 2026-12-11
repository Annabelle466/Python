from pathlib import Path
import tkinter as tk
import pygame

SOUNDS_DIR = Path(__file__).parent / "sounds"
SUPPORTED_EXTS = {".wav", ".mp3", ".ogg"}


def get_sound_files() -> list[Path]:
    SOUNDS_DIR.mkdir(exist_ok=True)
    return sorted(
        p for p in SOUNDS_DIR.iterdir()
        if p.is_file() and p.suffix.lower() in SUPPORTED_EXTS
    )


def load_sounds(files: list[Path]) -> dict[Path, pygame.mixer.Sound]:
    sounds: dict[Path, pygame.mixer.Sound] = {}
    for path in files:
        try:
            sounds[path] = pygame.mixer.Sound(str(path))
        except pygame.error as exc:
            print(f"Skipping {path.name}: {exc}")
    return sounds


def play_sound(sound: pygame.mixer.Sound):
    sound.play()


def stop_all():
    pygame.mixer.stop()


def build_ui():
    pygame.mixer.init()

    root = tk.Tk()
    root.title("Python Soundboard")
    root.minsize(360, 220)

    files = get_sound_files()
    sounds = load_sounds(files)

    if not sounds:
        tk.Label(
            root,
            text="Add .wav, .mp3, or .ogg files to the 'sounds' folder and restart.",
            wraplength=320,
            pady=24,
        ).pack()
    else:
        for idx, sound_path in enumerate(sounds):
            sound = sounds[sound_path]
            label = sound_path.stem
            if idx < 9:
                key = str(idx + 1)
                root.bind(key, lambda event, s=sound: play_sound(s))
                label = f"[{key}] {label}"

            tk.Button(
                root,
                text=label,
                command=lambda s=sound: play_sound(s),
                width=28,
                pady=6,
            ).pack(pady=4)

    root.bind("<Escape>", lambda event: stop_all())

    tk.Button(
        root,
        text="Stop All [Esc]",
        command=stop_all,
        width=28,
        pady=6,
    ).pack(pady=(12, 12))

    root.mainloop()


if __name__ == "__main__":
    build_ui()
