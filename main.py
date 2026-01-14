import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk, ImageSequence

class EmojiGochi:
    def __init__(self, root):
        self.root = root
        self.root.title("Mood Box")
        self.root.geometry("600x600")
        self.root.configure(bg="#201f1f")

        # --- ANIMATION & DATA ---
        self.frames = []
        self.animation_job = None
        self.current_frame = 0
        self.moods = ["Happy", "Sad", "Love", "Blush", "Laugh", "Angry", "Worry", "Sleepy"]

        # --- 1. FACE VIEW (The Main Screen) ---
        self.face_view = tk.Frame(root, bg="#201f1f")
        
        # IMPORTANT: Pack nav_frame FIRST so it claims the bottom space
        self.nav_frame = tk.Frame(self.face_view, bg="#201f1f")
        self.nav_frame.pack(side="bottom", fill="x", pady=20)

        # Pack face_label SECOND so it fills the remaining top space
        self.face_label = tk.Label(self.face_view, bg="#201f1f")
        self.face_label.pack(side="top", expand=True, fill="both")

        # Buttons in the Face View
        tk.Button(self.nav_frame, text="MOODS", command=self.show_mood_menu, 
                  width=10, bg="#444", fg="white").pack(side="left", expand=True)
        tk.Button(self.nav_frame, text="BTN 2", width=10, bg="#444", fg="white").pack(side="left", expand=True)
        tk.Button(self.nav_frame, text="BTN 3", width=10, bg="#444", fg="white").pack(side="left", expand=True)

        # --- 2. MOOD MENU VIEW (The Grid Screen) ---
        self.menu_view = tk.Frame(root, bg="#201f1f")
        tk.Label(self.menu_view, text="How are you feeling?", bg="#201f1f", fg="white", font=("Arial", 14)).pack(pady=20)
        
        grid_container = tk.Frame(self.menu_view, bg="#201f1f")
        grid_container.pack(expand=True)

        for i, m in enumerate(self.moods):
            btn = tk.Button(grid_container, text=m, width=12, height=3, bg="#555", fg="white",
                            command=lambda mood=m: self.select_mood(mood))
            btn.grid(row=i//3, column=i%3, padx=5, pady=5)

        # --- INITIAL STATE ---
        # ONLY pack the menu view at the start
        self.menu_view.pack(expand=True, fill="both")
        self.load_new_gif("happy")

    # --- NAVIGATION METHODS ---
    def show_mood_menu(self):
        self.face_view.pack_forget()
        self.menu_view.pack(expand=True, fill="both")

    def select_mood(self, mood):
        self.load_new_gif(mood)
        self.menu_view.pack_forget()
        self.face_view.pack(expand=True, fill="both")

    # --- ANIMATION METHODS ---
    def load_new_gif(self, mood_name):
        if self.animation_job:
            self.root.after_cancel(self.animation_job)
        
        path = f"faces/{mood_name.lower()}.gif"
        try:
            img = Image.open(path)
            self.frames = []
            self.durations = [] # New list to hold timing for each frame

            for frame in ImageSequence.Iterator(img):
                self.frames.append(ImageTk.PhotoImage(frame.copy().convert('RGBA')))
                # Get duration for THIS specific frame, default to 100 if missing
                d = frame.info.get('duration', 100)
                if d <= 20: d = 50 # "Safety floor" for 0ms frames
                self.durations.append(d)

            self.current_frame = 0
            self.play_animation()
        except FileNotFoundError:
            self.face_label.config(text=f"Missing: {path}", image='', fg='white')

    def play_animation(self):
            if self.frames:
                # Get the specific delay for the current frame
                current_delay = self.durations[self.current_frame]
                
                self.face_label.configure(image=self.frames[self.current_frame])
                
                # Move to the next frame index
                self.current_frame = (self.current_frame + 1) % len(self.frames)
                
                # Schedule next frame using the unique delay
                self.animation_job = self.root.after(current_delay, self.play_animation)

if __name__ == "__main__":
    root = tk.Tk()
    app = EmojiGochi(root)
    root.mainloop()