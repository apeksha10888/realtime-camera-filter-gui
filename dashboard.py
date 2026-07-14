import tkinter as tk
from tkinter import Toplevel, ttk
from PIL import Image, ImageTk
import cv2

class Dashboard(tk.Tk):
    def __init__(self, on_capture_callback):
        super().__init__()
        self.title("Image Processing Dashboard")
        self.geometry("700x600")
        self.configure(bg="#2c3e50")
        
        # Callback function triggered when "Capture" is clicked
        self.on_capture = on_capture_callback
        
        # UI Layout Elements
        title_label = tk.Label(self, text="Live Camera Feed", font=("Helvetica", 14, "bold"), fg="white", bg="#2c3e50")
        title_label.pack(pady=10)
        
        self.live_label = tk.Label(self, text="Initializing Camera...", bg="black", width=640, height=480)
        self.live_label.pack(padx=20, pady=10)
        
        # Control Buttons Container
        btn_frame = tk.Frame(self, bg="#2c3e50")
        btn_frame.pack(pady=15)
        
        capture_btn = ttk.Button(btn_frame, text="📸 Capture & Apply Filters", command=self.on_capture)
        capture_btn.pack(side="left", padx=10)
        
        exit_btn = ttk.Button(btn_frame, text="❌ Exit App", command=self.destroy)
        exit_btn.pack(side="left", padx=10)
        
        self.dashboard_window = None
        
        # PERSISTENT CACHE to prevent garbage collection of image references
        self.image_cache = []

    def show_live(self, frame):
        """Converts an OpenCV BGR numpy frame into a Tkinter compatible format."""
        if frame is None:
            return
            
        try:
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            resized_frame = cv2.resize(rgb_frame, (540, 400))
            
            img = Image.fromarray(resized_frame)
            img_tk = ImageTk.PhotoImage(image=img)
            
            self.live_label.config(image=img_tk, text="")
            self.live_label.image = img_tk  # Track reference to prevent garbage collection
        except Exception as e:
            print(f"Display error: {e}")

    def show_dashboard(self, images):
        """Generates a clean 4x4 pop-up window grid displaying the filtered images."""
        if self.dashboard_window is not None and self.dashboard_window.winfo_exists():
            self.dashboard_window.destroy()
            
        self.dashboard_window = Toplevel(self)
        self.dashboard_window.title("Processed Filter Gallery")
        self.dashboard_window.geometry("950x800")
        self.dashboard_window.configure(bg="#34495e")
        
        # Clear the old cached references before storing new ones
        self.image_cache.clear()
        
        cols = 4
        
        for idx, (title, img_data) in enumerate(images):
            if img_data is None:
                continue
                
            # Convert channel spaces gracefully depending on filter outputs
            if len(img_data.shape) == 2:
                rgb_img = cv2.cvtColor(img_data, cv2.COLOR_GRAY2RGB)
            else:
                rgb_img = cv2.cvtColor(img_data, cv2.COLOR_BGR2RGB)
                
            resized_img = cv2.resize(rgb_img, (200, 150))
            pil_img = Image.fromarray(resized_img)
            img_tk = ImageTk.PhotoImage(image=pil_img)
            
            # CRITICAL: Keep a reference to the image object in our cache list
            # so that python does not garbage collect it.
            self.image_cache.append(img_tk)
            
            # Individual Frame Box
            box = tk.Frame(self.dashboard_window, bd=2, relief="groove", bg="#ecf0f1")
            row, col = idx // cols, idx % cols
            box.grid(row=row, column=col, padx=12, pady=12)
            
            lbl_text = tk.Label(box, text=title, font=("Helvetica", 10, "bold"), bg="#ecf0f1", fg="#2c3e50")
            lbl_text.pack(pady=2)
            
            # Fixed invalid background color name here (changed '#black' to 'black')
            lbl_img = tk.Label(box, image=img_tk, bg="black")
            lbl_img.pack()
