import tkinter as tk
from tkinter import ttk

class ButtonApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Social Buttons")
        self.root.geometry("400x200")
        self.root.configure(bg="#f0f0f0")
        
        # Title
        title = tk.Label(root, text="Social Actions", font=("Arial", 18, "bold"), bg="#f0f0f0")
        title.pack(pady=20)
        
        # Button frame
        button_frame = tk.Frame(root, bg="#f0f0f0")
        button_frame.pack(pady=20)
        
        # Like button
        self.like_btn = tk.Button(
            button_frame,
            text="👍 Like",
            width=12,
            height=2,
            bg="white",
            fg="black",
            font=("Arial", 12),
            activebackground="green",
            activeforeground="white",
            command=self.on_like_click
        )
        self.like_btn.pack(side=tk.LEFT, padx=10)
        
        # Share button
        self.share_btn = tk.Button(
            button_frame,
            text="↗ Share",
            width=12,
            height=2,
            bg="white",
            fg="black",
            font=("Arial", 12),
            activebackground="green",
            activeforeground="white",
            command=self.on_share_click
        )
        self.share_btn.pack(side=tk.LEFT, padx=10)
        
        # Follow button
        self.follow_btn = tk.Button(
            button_frame,
            text="✓ Follow",
            width=12,
            height=2,
            bg="white",
            fg="black",
            font=("Arial", 12),
            activebackground="green",
            activeforeground="white",
            command=self.on_follow_click
        )
        self.follow_btn.pack(side=tk.LEFT, padx=10)
        
        # Status label
        self.status = tk.Label(root, text="", font=("Arial", 10), bg="#f0f0f0", fg="green")
        self.status.pack(pady=20)
        
        # Track button states
        self.button_states = {"like": False, "share": False, "follow": False}
    
    def on_like_click(self):
        self.button_states["like"] = not self.button_states["like"]
        color = "green" if self.button_states["like"] else "white"
        text_color = "white" if self.button_states["like"] else "black"
        self.like_btn.config(bg=color, fg=text_color)
        self.update_status()
    
    def on_share_click(self):
        self.button_states["share"] = not self.button_states["share"]
        color = "green" if self.button_states["share"] else "white"
        text_color = "white" if self.button_states["share"] else "black"
        self.share_btn.config(bg=color, fg=text_color)
        self.update_status()
    
    def on_follow_click(self):
        self.button_states["follow"] = not self.button_states["follow"]
        color = "green" if self.button_states["follow"] else "white"
        text_color = "white" if self.button_states["follow"] else "black"
        self.follow_btn.config(bg=color, fg=text_color)
        self.update_status()
    
    def update_status(self):
        active = [k for k, v in self.button_states.items() if v]
        if active:
            self.status.config(text=f"Active: {', '.join(active).title()}")
        else:
            self.status.config(text="")

if __name__ == "__main__":
    root = tk.Tk()
    app = ButtonApp(root)
    root.mainloop()
