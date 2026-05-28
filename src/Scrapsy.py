import tkinter as tk
from tkinter import filedialog
import threading
import sys
import os

# Add current directory to path to import scrapy module
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    import yt_scrapy as sc
except ImportError:
    # Fallback: try direct import
    from yt_scrapy import scrape_youtube_comments
    class sc:
        scrape_youtube_comments = scrape_youtube_comments

root = tk.Tk()
root.title("yt_scrapy GUI")
root.geometry("650x500")
root.configure(bg="#eeeeee", relief="flat")

# For tk widgets globally
root.option_add("*Background", "#eeeeee")

# ---------- CONTAINER ----------

container = tk.Frame(root)
container.pack(fill="both", expand=True)

# ---------- CANVAS ----------

canvas = tk.Canvas(
    container,
    highlightthickness=0
)

canvas.pack(
    side="left",
    fill="both",
    expand=True
)

# ---------- SCROLLBAR ----------

scrollbar = tk.Scrollbar(
    container,
    orient="vertical",
    command=canvas.yview
)

scrollbar.pack(
    side="right",
    fill="y"
)

canvas.configure(
    yscrollcommand=scrollbar.set
)

# ---------- FORM FRAME ----------

form_frame = tk.Frame(canvas)

canvas_window = canvas.create_window(
    (0, 0),
    window=form_frame,
    anchor="nw"
)

# ---------- UPDATE SCROLL REGION ----------

def update_scrollregion(event):
    canvas.configure(
        scrollregion=canvas.bbox("all")
    )

form_frame.bind(
    "<Configure>",
    update_scrollregion
)

# ---------- RESIZE WIDTH ----------

def resize_canvas(event):

    canvas.itemconfig(
        canvas_window,
        width=event.width
    )

canvas.bind(
    "<Configure>",
    resize_canvas
)

# ---------- GRID ----------

form_frame.columnconfigure(0, weight=1)
form_frame.columnconfigure(1, weight=2)
form_frame.columnconfigure(2, weight=0)

FIELD_WIDTH = 50
BORDER_COLOR = "#cccccc"
FOCUS_COLOR  = "#000000"

# ---------- TITLE ----------

title = tk.Label(
    form_frame,
    text="Youtube Comments Scraper",
    font=("Arial", 14)
)

title.grid(
    row=0,
    column=0,
    columnspan=2,
    sticky="ew",
    pady=30
)

# ---------- URL ----------

tk.Label(
    form_frame,
    text="URL"
).grid(
    row=1,
    column=0,
    sticky="w",
    padx=25,
    pady=12
)

url = tk.Entry(
    form_frame,
    width=FIELD_WIDTH,
    relief="flat",
    bd=0,
    highlightthickness=1,
    highlightbackground=BORDER_COLOR,  # border color (unfocused)
    highlightcolor=FOCUS_COLOR,       # border color (focused)
)

url.grid(
    row=1,
    column=1,
    sticky="w"
)

# ---------- TWEETS ----------

tk.Label(
    form_frame,
    text="Max. Comments"
).grid(
    row=2,
    column=0,
    sticky="w",
    padx=25,
    pady=12
)

n_comments = tk.Spinbox(
    form_frame,
    from_=0,
    to=1000,
    width=FIELD_WIDTH - 1,
    relief="flat",
    bd=0,
    highlightthickness=1,
    highlightbackground=BORDER_COLOR,  # border color (unfocused)
    highlightcolor=FOCUS_COLOR,       # border color (focused)
)

n_comments.grid(
    row=2,
    column=1,
    sticky="w"
)

# ---------- OUTPUT TEXT AREA ----------

tk.Label(
    form_frame,
    text="Status"
).grid(
    row=3,
    column=0,
    sticky="w",
    padx=25,
    pady=12
)

output_text = tk.Text(
    form_frame,
    height=10,
    width=50,
    wrap=tk.WORD,
    relief="flat",
    bd=0,
    highlightthickness=1,
    highlightbackground=BORDER_COLOR,  # border color (unfocused)
    highlightcolor=FOCUS_COLOR,       # border color (focused)
)

output_text.grid(
    row=3,
    column=1,
    sticky="w",
    pady=5
)

# Add scrollbar to text widget
output_scrollbar = tk.Scrollbar(form_frame, command=output_text.yview)
output_scrollbar.grid(row=3, column=2, sticky="ns")
output_text.config(yscrollcommand=output_scrollbar.set)

# ---------- FUNCTIONS ----------

folder_path = "output/"  # Default path if user cancels

def log_output(message):
    """Add message to output text widget"""
    output_text.insert(tk.END, f"{message}\n")
    output_text.see(tk.END)
    root.update()
'''
def print_values():
    print("URL:", url.get())
    print("Max. Comments:", n_comments.get())
'''

def get_comments_thread():
    """Run scraper in separate thread to prevent UI freeze"""
    try:
        output_text.delete(1.0, tk.END)
        log_output("Starting scraper...")
        
        url_value = url.get()
        if not url_value:
            log_output("ERROR: Please enter a URL")
            return
        
        comments_value = n_comments.get()
        if not comments_value or int(comments_value) <= 0:
            log_output("ERROR: Please enter a valid number of comments")
            return
        
        log_output(f"URL: {url_value}")
        log_output(f"Max Comments: {comments_value}")
        log_output(f"Output Folder: {folder_path}")
        log_output("--"*10)

        sc.scrape_youtube_comments(
            folder_path=folder_path,
            VIDEO_URL=url_value,
            MAX_COMMENTS=int(comments_value),
            log_output=log_output
        )
        log_output(f"Files saved to {folder_path} folder.")
        
    except Exception as e:
        log_output(f"ERROR: {str(e)}")
        import traceback
        log_output(traceback.format_exc())

def get_comments():
    """Start scraper in background thread"""
    thread = threading.Thread(target=get_comments_thread, daemon=True)
    thread.start()

def select_folder():
    global folder_path
    selected = filedialog.askdirectory(
        title="Select a Folder",
        initialdir="/"
    )
    if selected:
        folder_path = selected + "/"
        log_output(f"Output folder set to: {folder_path}")

# ---------- BUTTONS ----------

def on_enter(e):
    e.widget.configure(background="#007fff", fg="#ffffff")

def on_leave(e):
    e.widget.configure(background="#cccccc", fg="#000000")

button1 = tk.Button(
    form_frame,
    text="Get Data",
    width=16,
    command=get_comments,
    bg="#cccccc",
    fg="#000000",
    borderwidth=5, 
    highlightthickness=0, 
    relief="flat"
)

button1.grid(
    row=4,
    column=1,
    sticky="w",
    padx=5,
    pady=40
)

button1.bind("<Enter>", on_enter)
button1.bind("<Leave>", on_leave)

button2 = tk.Button(
    form_frame,
    text="Select Folder",
    width=16,
    command=select_folder,
    activebackground="green",
    bg="#cccccc",
    fg="#000000",
    borderwidth=5, 
    highlightthickness=0, 
    relief="flat"  
)

button2.grid(
    row=4,
    column=0,
    sticky="w",
    padx=25,
    pady=40,
    ipadx=10
)

button2.bind("<Enter>", on_enter)
button2.bind("<Leave>", on_leave)
# ---------- OPTIONAL SCROLL SUPPORT ----------
# ONLY scrollbar drag
# NO custom MouseWheel bindings

# ---------- START ----------

root.mainloop()