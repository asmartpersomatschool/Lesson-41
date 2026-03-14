#Learn to handle keyboard and mouse events in Tkinter! Students will create an interactive application that responds to key presses and button clicks, understanding event-driven programming and event binding concepts.
import tkinter as tk
def on_key_press(event):
    print(f"Key pressed: {event.char}")
def on_mouse_click(event):
    print(f"Mouse clicked at ({event.x}, {event.y})")
root = tk.Tk()
root.title("Interactive App")

#Create a virus scanner simulation with pop-up alerts using Tkinter! Students will learn to use messagebox to display warning dialogs, understand button commands, and create interactive alert systems for desktop applications.
import tkinter as tk
from tkinter import messagebox
def simulate_scan():
    # In a real app, a scan function would run here.
    # We simulate a "virus" detection for demonstration.
    messagebox.showwarning("Scan Result", "Potential threat detected! 1 file flagged as malicious.")

def show_info_alert():
    messagebox.showinfo("System Status", "All background processes are running smoothly.")

def show_error_alert():
    messagebox.showerror("CRITICAL ERROR", "System files corrupted. Immediate action required!")

def ask_quarantine():
    response = messagebox.askyesno("Action Required", "Malicious file found: 'virus.exe'. Do you want to move it to quarantine?")
    if response:
        messagebox.showinfo("Action Taken", "File moved to quarantine.")
    else:
        messagebox.showinfo("Action Taken", "File left in place (DANGEROUS).")
root = tk.Tk()
root.title("Virus Scanner Simulation")
root.geometry("400x300")
label = tk.Label(root, text="Welcome to the Virus Scanner Simulation", font=("Helvetcia", 12))
label.pack(pady=20)
scan_button = tk.Button(root, text="Simulate Scan & Alert", command=simulate_scan)
scan_button.pack(pady=5)
info_button = tk.Button(root, text="Show Info Alert", command=show_info_alert)
info_button.pack(pady=5)
error_button = tk.Button(root, text="Show Error Alert", command=show_error_alert)
error_button.pack(pady=5)
question_button = tk.Button(root, text="Ask Quarantine Question", command=ask_quarantine)
question_button.pack(pady=5)
root.mainloop()