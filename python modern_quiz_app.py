import tkinter as tk
from tkinter import messagebox
from tkinter.ttk import Progressbar, Style

# ---------------- QUIZ DATA ----------------
quiz_data = [
    {"question": "What is the output of print(2 ** 3)?",
     "options": ["6", "8", "9", "5"], "answer": "8"},
    {"question": "Which keyword is used to define a function in Python?",
     "options": ["func", "def", "define", "lambda"], "answer": "def"},
    {"question": "Which of the following is a Python data type?",
     "options": ["int", "real", "num", "decimal"], "answer": "int"},
    {"question": "What symbol is used to start a comment in Python?",
     "options": ["//", "#", "<!--", "%"], "answer": "#"},
    {"question": "What does len() function do?",
     "options": ["Counts items", "Returns length", "Both A and B", "None"], "answer": "Both A and B"}
]

# ---------------- GLOBAL VARIABLES ----------------
current_q = 0
score = 0
time_left = 10
timer_running = False

# ---------------- FUNCTIONS ----------------
def start_quiz():
    start_frame.pack_forget()
    quiz_frame.pack(fill="both", expand=True)
    load_question()

def load_question():
    global current_q, time_left, timer_running
    question_label.config(text=quiz_data[current_q]["question"])
    var.set(None)
    for i in range(4):
        option_buttons[i].config(text=quiz_data[current_q]["options"][i],
                                 value=quiz_data[current_q]["options"][i])
    time_left = 10
    timer_running = True
    update_timer()
    update_progress()

def update_timer():
    global time_left, timer_running
    if time_left > 0 and timer_running:
        timer_label.config(text=f"⏰ {time_left}s left")
        time_left -= 1
        window.after(1000, update_timer)
    elif time_left == 0:
        messagebox.showinfo("Time’s up!", "Moving to next question...")
        next_question()

def next_question():
    global current_q, score, timer_running
    timer_running = False
    selected = var.get()

    if selected == "":
        messagebox.showwarning("Warning", "Please select an option!")
        return

    if selected == quiz_data[current_q]["answer"]:
        score += 1

    current_q += 1

    if current_q < len(quiz_data):
        load_question()
    else:
        show_result()

def update_progress():
    progress['value'] = ((current_q) / len(quiz_data)) * 100

def show_result():
    quiz_frame.pack_forget()
    result_frame.pack(fill="both", expand=True)
    total = len(quiz_data)
    percentage = int((score / total) * 100)
    result_label.config(text=f"🎉 You scored {score}/{total}\n({percentage}%)")

def restart_quiz():
    global current_q, score
    current_q = 0
    score = 0
    result_frame.pack_forget()
    start_frame.pack(fill="both", expand=True)

# ---------------- MAIN WINDOW ----------------
window = tk.Tk()
window.title("Python Quiz App")
window.geometry("750x550")
window.config(bg="#F9FAFB")

# ---------------- STYLES ----------------
bg_color = "#F9FAFB"
card_color = "#FFFFFF"
primary_color = "#3B82F6"
accent_color = "#2563EB"

# Button hover effect
def on_enter(e):
    e.widget['background'] = accent_color

def on_leave(e):
    e.widget['background'] = primary_color

# ---------------- START SCREEN ----------------
start_frame = tk.Frame(window, bg=bg_color)
title = tk.Label(start_frame, text="🎯 Python Quiz App", font=("Poppins", 28, "bold"), fg=accent_color, bg=bg_color)
title.pack(pady=50)
desc = tk.Label(start_frame, text="Test your Python skills with fun multiple-choice questions!",
                font=("Poppins", 14), bg=bg_color, fg="#374151")
desc.pack(pady=20)
start_btn = tk.Button(start_frame, text="Start Quiz 🚀", command=start_quiz,
                      font=("Poppins", 16, "bold"), bg=primary_color, fg="white", activebackground=accent_color,
                      relief="flat", padx=30, pady=10, cursor="hand2")
start_btn.pack(pady=40)
start_btn.bind("<Enter>", on_enter)
start_btn.bind("<Leave>", on_leave)
start_frame.pack(fill="both", expand=True)

# ---------------- QUIZ SCREEN ----------------
quiz_frame = tk.Frame(window, bg=bg_color)

# Card container
card = tk.Frame(quiz_frame, bg=card_color, bd=0, relief="flat", padx=30, pady=30)
card.pack(padx=100, pady=50, fill="both", expand=True)

timer_label = tk.Label(card, text="⏰ 10s left", font=("Poppins", 13, "bold"), fg="#EF4444", bg=card_color)
timer_label.pack(anchor="ne")

question_label = tk.Label(card, text="", font=("Poppins", 18, "bold"), bg=card_color, fg="#111827", wraplength=600, justify="center")
question_label.pack(pady=20)

var = tk.StringVar(value="")
option_buttons = []
for i in range(4):
    btn = tk.Radiobutton(card, text="", variable=var, value="", font=("Poppins", 14),
                         bg=card_color, fg="#374151", selectcolor="#DBEAFE", anchor="w", padx=20, pady=5)
    btn.pack(fill="x", pady=5)
    option_buttons.append(btn)

next_btn = tk.Button(card, text="Next ➜", command=next_question, font=("Poppins", 14, "bold"),
                     bg=primary_color, fg="white", relief="flat", padx=20, pady=8, cursor="hand2")
next_btn.pack(pady=20)
next_btn.bind("<Enter>", on_enter)
next_btn.bind("<Leave>", on_leave)

# Progress Bar
Style().configure("TProgressbar", thickness=10, troughcolor="#E5E7EB", background=accent_color)
progress = Progressbar(quiz_frame, orient="horizontal", mode="determinate", length=500)
progress.pack(pady=(0, 20))

# ---------------- RESULT SCREEN ----------------
result_frame = tk.Frame(window, bg=bg_color)
res_title = tk.Label(result_frame, text="🏁 Quiz Completed!", font=("Poppins", 26, "bold"), bg=bg_color, fg=accent_color)
res_title.pack(pady=50)
result_label = tk.Label(result_frame, text="", font=("Poppins", 18), bg=bg_color, fg="#111827")
result_label.pack(pady=30)
restart_btn = tk.Button(result_frame, text="🔁 Restart Quiz", command=restart_quiz,
                        font=("Poppins", 14, "bold"), bg=primary_color, fg="white", relief="flat",
                        padx=25, pady=8, cursor="hand2")
restart_btn.pack()
restart_btn.bind("<Enter>", on_enter)
restart_btn.bind("<Leave>", on_leave)

# ---------------- RUN APP ----------------
window.mainloop()
