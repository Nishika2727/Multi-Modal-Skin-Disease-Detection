import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
import random

# ---------- MAIN WINDOW ----------
app = tk.Tk()
app.title("Multi-Modal Skin Disease Detection System")
app.geometry("520x650")
app.configure(bg="#f2f2f2")

# ---------- GLOBAL DATA ----------
diseases_info = {
    "Acne": "Avoid oily food, wash face twice daily, avoid touching pimples.",
    "Eczema": "Moisturize regularly, avoid harsh soaps, reduce stress.",
    "Psoriasis": "Avoid triggers, keep skin moisturized, consult dermatologist.",
    "Melanoma": "Avoid sun exposure, use sunscreen, consult doctor immediately.",
    "Normal Skin": "Maintain hygiene, stay hydrated, use sunscreen."
}

current_disease = ""
current_risk = ""
confidence = 0

# ---------- FRAME MANAGER ----------
frames = {}

def show_frame(name):
    frames[name].tkraise()

# ---------- DASHBOARD 1 : IMAGE UPLOAD ----------
frame1 = tk.Frame(app, bg="#d9e8ff")
frames["image"] = frame1
frame1.place(x=0, y=0, width=520, height=650)

tk.Label(
    frame1,
    text="Skin Disease Detection",
    font=("Arial", 20, "bold"),
    bg="#1f4bd8",
    fg="white"
).pack(fill="x", pady=10)

image_label = tk.Label(frame1, bg="#d9e8ff")
image_label.pack(pady=20)

def upload_image():
    global img
    path = filedialog.askopenfilename()
    if path:
        img = Image.open(path).resize((250, 250))
        img = ImageTk.PhotoImage(img)
        image_label.config(image=img)

tk.Button(
    frame1,
    text="Upload Skin Image",
    font=("Arial", 12),
    bg="#4CAF50",
    fg="white",
    command=upload_image
).pack(pady=10)

tk.Button(
    frame1,
    text="Next →",
    font=("Arial", 12),
    command=lambda: show_frame("metadata")
).pack(pady=20)

# ---------- DASHBOARD 2 : METADATA ----------
frame2 = tk.Frame(app, bg="#fff3cd")
frames["metadata"] = frame2
frame2.place(x=0, y=0, width=520, height=650)

tk.Label(
    frame2,
    text="Patient Details",
    font=("Arial", 18, "bold"),
    bg="#ff9800",
    fg="white"
).pack(fill="x", pady=10)

tk.Label(frame2, text="Patient Name", bg="#fff3cd").pack()
name_entry = tk.Entry(frame2)
name_entry.pack()

tk.Label(frame2, text="Age", bg="#fff3cd").pack()
age_entry = tk.Entry(frame2)
age_entry.pack()

tk.Label(frame2, text="Weight (kg)", bg="#fff3cd").pack()
weight_entry = tk.Entry(frame2)
weight_entry.pack()

tk.Label(frame2, text="Sex", bg="#fff3cd").pack()
sex_var = tk.StringVar(value="Female")
tk.OptionMenu(frame2, sex_var, "Male", "Female").pack()

tk.Label(frame2, text="Lesion Location", bg="#fff3cd").pack()
loc_var = tk.StringVar(value="Face")
tk.OptionMenu(frame2, loc_var, "Face", "Arm", "Leg", "Foot", "Back").pack()

# ---------- DASHBOARD 3 : RESULT ----------
frame3 = tk.Frame(app, bg="#e8f5e9")
frames["result"] = frame3
frame3.place(x=0, y=0, width=520, height=650)

result_label = tk.Label(
    frame3,
    font=("Arial", 14),
    bg="#e8f5e9",
    justify="center"
)
result_label.pack(pady=80)

tk.Button(
    frame3,
    text="View Safety & Info →",
    font=("Arial", 12),
    bg="#673ab7",
    fg="white",
    command=lambda: show_frame("info")
).pack(pady=20)

# ---------- DASHBOARD 4 : DISEASE INFO ----------
frame4 = tk.Frame(app, bg="#fce4ec")
frames["info"] = frame4
frame4.place(x=0, y=0, width=520, height=650)

info_label = tk.Label(
    frame4,
    font=("Arial", 13),
    bg="#fce4ec",
    wraplength=450,
    justify="left"
)
info_label.pack(pady=80)

# ---------- DASHBOARD 5 : REPORT ----------
frame5 = tk.Frame(app, bg="#ffffff")
frames["report"] = frame5
frame5.place(x=0, y=0, width=520, height=650)

tk.Label(
    frame5,
    text="Medical Report / Prescription",
    font=("Arial", 18, "bold"),
    bg="#0d6efd",
    fg="white"
).pack(fill="x", pady=10)

report_label = tk.Label(
    frame5,
    font=("Courier New", 12),
    bg="#ffffff",
    justify="left",
    wraplength=480
)
report_label.pack(pady=20)

tk.Button(
    frame5,
    text="← Back",
    command=lambda: show_frame("info")
).pack(pady=10)

# ---------- PREDICTION ----------
def predict():
    global current_disease, current_risk, confidence

    current_disease = random.choice(list(diseases_info.keys()))
    confidence = random.randint(65, 95)

    if current_disease == "Melanoma":
        current_risk = "High Risk"
        color = "red"
    elif confidence > 80:
        current_risk = "Medium Risk"
        color = "orange"
    else:
        current_risk = "Low Risk"
        color = "green"

    result_label.config(
        text=f"Disease: {current_disease}\n"
             f"Confidence: {confidence}%\n"
             f"Risk Level: {current_risk}",
        fg=color
    )

    info_label.config(
        text=f"{current_disease}\n\n"
             f"{diseases_info[current_disease]}\n\n"
             "Safety Advice:\n"
             "• Maintain hygiene\n"
             "• Avoid self-medication\n"
             "• Consult a dermatologist"
    )

    show_frame("result")

# ---------- REPORT GENERATION ----------
def generate_report():
    report_text = (
        f"Patient Name : {name_entry.get()}\n"
        f"Age          : {age_entry.get()} years\n"
        f"Weight       : {weight_entry.get()} kg\n"
        f"Sex          : {sex_var.get()}\n"
        f"Lesion Site  : {loc_var.get()}\n\n"
        f"Diagnosis    : {current_disease}\n"
        f"Confidence   : {confidence}%\n"
        f"Risk Level   : {current_risk}\n\n"
        "Advice:\n"
        "• Maintain skin hygiene\n"
        "• Avoid excessive sun exposure\n"
        "• Do not self-medicate\n"
        "• Consult dermatologist if symptoms worsen\n\n"
        "Note:\n"
        "This is an auto-generated academic report\n"
        "and not a real medical prescription."
    )
    report_label.config(text=report_text)
    show_frame("report")

tk.Button(
    frame4,
    text="Generate Report / Prescription →",
    font=("Arial", 12),
    bg="#198754",
    fg="white",
    command=generate_report
).pack(pady=15)

tk.Button(
    frame2,
    text="Predict →",
    font=("Arial", 12),
    bg="#2196F3",
    fg="white",
    command=predict
).pack(pady=20)

tk.Button(
    frame2,
    text="← Back",
    command=lambda: show_frame("image")
).pack()

# ---------- START ----------
show_frame("image")
app.mainloop()
