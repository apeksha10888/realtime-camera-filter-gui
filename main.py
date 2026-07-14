import cv2
import os
import tkinter as tk

from camera import Camera
from dashboard import Dashboard
from filters import Filters

# Initialize core modules
camera = Camera()
filters = Filters()
os.makedirs("captures", exist_ok=True)

def capture_and_process():
    """Triggered on button press. Processes all filters on the current active frame."""
    frame = camera.get_frame()
    if frame is None:
        return

    # Save snapshot
    cv2.imwrite("captures/original.jpg", frame)

    # Compile array computations
    images = [
        ("Original", frame),
        ("Gray", filters.grayscale(frame)),
        ("Gaussian", filters.gaussian(frame)),
        ("Median", filters.median(frame)),
        ("Bilateral", filters.bilateral(frame)),
        ("Canny", filters.canny(frame)),
        ("Negative", filters.negative(frame)),
        ("HSV", filters.hsv(frame)),
        ("Sharpen", filters.sharpen(frame)),
        ("Emboss", filters.emboss(frame)),
        ("Sepia", filters.sepia(frame)),
        ("Binary", filters.binary(frame)),
        ("Adaptive", filters.adaptive(frame)),
        ("Sobel", filters.sobel(frame)),
        ("Laplacian", filters.laplacian(frame)),
        ("Cartoon", filters.cartoon(frame))
    ]

    # Present to UI
    dashboard.show_dashboard(images)

def update_loop():
    """Non-blocking frame acquisition run loop managed directly by Tkinter."""
    frame = camera.get_frame()
    if frame is not None:
        dashboard.show_live(frame)
        
    # Check for OpenCV window termination hooks or fallbacks
    if cv2.waitKey(1) & 0xFF == ord("q"):
        on_close()
        return

    # Call this loop function again in 15 milliseconds (~60 FPS target lifecycle)
    dashboard.after(15, update_loop)

def on_close():
    """Graceful cleanup handler when application shuts down."""
    camera.release()
    cv2.destroyAllWindows()
    dashboard.destroy()

# Passing structural functions into the Dashboard interface safely
dashboard = Dashboard(on_capture_callback=capture_and_process)
dashboard.protocol("WM_DELETE_WINDOW", on_close)

# Start execution loops seamlessly
dashboard.after(0, update_loop)
dashboard.mainloop()
