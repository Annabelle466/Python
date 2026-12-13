from pathlib import Path
import tkinter as tk
#creates a desktop soundboard
import pygame
#audio playback and scans the sound folder
#preloads sound clips, builds a button for each audio, triggers the sounds with mouse clicks or numbers 1-9

SOUNDS_DIR = Path(__file__).parent / "sounds"
#finds the sound folder wherever you run the program from
SUPPORTED_EXTS = {".wav", ".mp3", ".ogg"}
#keeps the actual files lowercase and sorts the alphabetically 

def get_sound_files() -> list[Path]:
    SOUNDS_DIR.mkdir(exist_ok=True)
    #creates the sound folder automatically if it is missing
    return sorted(
        p for p in SOUNDS_DIR.iterdir()
        #lists everything in sounds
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
    #starts the audio engine

    root = tk.Tk()
    #creates a main window with a title and minimum size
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
                #pressing keys 1-9 triggers the first nine audios
                key = str(idx + 1)
                root.bind(key, lambda event, s=sound: play_sound(s))
                label = f"[{key}] {label}"

            tk.Button(
                root,
                text=label,
                command=lambda s=sound: play_sound(s),
                #captures  a speific loop iteration sound object so it doesnt bind every button
                width=28,
                pady=6,
            ).pack(pady=4)

    root.bind("<Escape>", lambda event: stop_all())
    #pressing escape stops the function
    

    tk.Button(
        root,
        text="Stop All [Esc]",
        command=stop_all,
        width=28,
        pady=6,
    ).pack(pady=(12, 12))

    root.mainloop() 
    #keeps the window open and continuously listens for button clicks until it is closed


if __name__ == "__main__":
    build_ui()
