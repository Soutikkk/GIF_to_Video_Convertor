import tkinter as tk
from tkinter import filedialog, messagebox
import moviepy.editor as mp
import os
import threading

class GifConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("GIF to Video Converter")
        self.root.geometry("450x250")
        self.root.resizable(False, False)
        
        # Configure a clean, beginner-friendly layout with padding
        self.root.configure(padx=20, pady=20)
        
        # --- Variables ---
        self.gif_path = tk.StringVar()
        self.mp4_path = tk.StringVar()
        
        # --- UI Components ---
        self.create_widgets()

    def create_widgets(self):
        # 1. Source GIF Selection
        tk.Label(self.root, text="Source GIF:", font=("Arial", 10, "bold")).pack(anchor="w")
        
        frame_src = tk.Frame(self.root)
        frame_src.pack(fill="x", pady=(0, 10))
        
        self.entry_src = tk.Entry(frame_src, textvariable=self.gif_path, width=45, state="readonly")
        self.entry_src.pack(side="left", padx=(0, 10))
        
        tk.Button(frame_src, text="Browse...", command=self.select_gif).pack(side="left")
        
        # 2. Destination MP4 Selection
        tk.Label(self.root, text="Save As (MP4):", font=("Arial", 10, "bold")).pack(anchor="w")
        
        frame_dest = tk.Frame(self.root)
        frame_dest.pack(fill="x", pady=(0, 15))
        
        self.entry_dest = tk.Entry(frame_dest, textvariable=self.mp4_path, width=45, state="readonly")
        self.entry_dest.pack(side="left", padx=(0, 10))
        
        tk.Button(frame_dest, text="Browse...", command=self.select_save_location).pack(side="left")
        
        # 3. Convert Button
        self.btn_convert = tk.Button(self.root, text="Convert to MP4", font=("Arial", 12, "bold"), 
                                     bg="#4CAF50", fg="white", command=self.start_conversion)
        self.btn_convert.pack(pady=10, fill="x")
        
        # 4. Status Label
        self.lbl_status = tk.Label(self.root, text="Ready", fg="gray")
        self.lbl_status.pack(side="bottom", anchor="w")

    def select_gif(self):
        """Opens a dialog to select a GIF file."""
        file_path = filedialog.askopenfilename(
            title="Select a GIF",
            filetypes=[("GIF Files", "*.gif")]
        )
        if file_path:
            self.gif_path.set(file_path)
            # Auto-fill destination path for convenience
            suggested_dest = os.path.splitext(file_path)[0] + ".mp4"
            self.mp4_path.set(suggested_dest)

    def select_save_location(self):
        """Opens a dialog to choose where to save the MP4 file."""
        file_path = filedialog.asksaveasfilename(
            title="Save MP4 As",
            defaultextension=".mp4",
            filetypes=[("MP4 Video", "*.mp4")]
        )
        if file_path:
            self.mp4_path.set(file_path)

    def start_conversion(self):
        """Initiates the conversion process in a separate thread."""
        src = self.gif_path.get()
        dest = self.mp4_path.get()
        
        if not src:
            messagebox.showwarning("Missing Input", "Please select a source GIF file.")
            return
        if not dest:
            messagebox.showwarning("Missing Output", "Please select a destination for the MP4 file.")
            return

        # Disable button and update status
        self.btn_convert.config(state="disabled", text="Converting...")
        self.lbl_status.config(text="Status: Converting... Please wait.", fg="blue")
        
        # Run conversion in a background thread to keep GUI responsive
        threading.Thread(target=self.convert_gif_to_mp4, args=(src, dest), daemon=True).start()

    def convert_gif_to_mp4(self, src, dest):
        """Handles the actual conversion using moviepy."""
        try:
            # Load the GIF
            clip = mp.VideoFileClip(src)
            # Write out to MP4 format (using libx264 for maximum compatibility)
            # We set logger=None to prevent moviepy from printing progress to the console
            clip.write_videofile(dest, codec="libx264", audio=False, logger=None)
            
            # Update GUI on success (use root.after to safely update from background thread)
            self.root.after(0, self.conversion_success)
        except Exception as e:
            # Update GUI on error
            self.root.after(0, self.conversion_error, str(e))
        finally:
            # Ensure clip resources are released if possible
            if 'clip' in locals():
                clip.close()

    def conversion_success(self):
        """Handles post-conversion GUI updates for success."""
        self.lbl_status.config(text="Status: Conversion successful!", fg="green")
        self.btn_convert.config(state="normal", text="Convert to MP4")
        messagebox.showinfo("Success", "GIF successfully converted to MP4!")

    def conversion_error(self, error_msg):
        """Handles post-conversion GUI updates for errors."""
        self.lbl_status.config(text="Status: Conversion failed.", fg="red")
        self.btn_convert.config(state="normal", text="Convert to MP4")
        messagebox.showerror("Error", f"An error occurred during conversion:\n\n{error_msg}")

if __name__ == "__main__":
    root = tk.Tk()
    app = GifConverterApp(root)
    root.mainloop()
