import tkinter as tk
from tkinter import messagebox
from datetime import datetime
import time
import threading
import random
from pygame import mixer

# ------------------------------
# Puzzle Generator
# ------------------------------
def generate_puzzle(puzzle_type, difficulty):
    if puzzle_type == "Math":
        if difficulty == "Easy":
            a, b = random.randint(1, 10), random.randint(1, 10)
            question = f"What is {a} + {b}?"
            answer = str(a + b)
        elif difficulty == "Medium":
            a, b = random.randint(10, 50), random.randint(1, 10)
            question = f"What is {a} * {b}?"
            answer = str(a * b)
        else:  # Hard
            a, b, c = random.randint(2, 10), random.randint(2, 10), random.randint(1, 5)
            question = f"What is ({a} * {b}) + {c}?"
            answer = str((a * b) + c)
    else:
        # Logic question fallback
        seq = [random.randint(1, 10) for _ in range(4)]
        question = f"Find the next number: {seq}"
        answer = str(seq[-1] + (seq[-1] - seq[-2]))

    return question, answer


# ------------------------------
# Alarm Sound Functions (pygame)
# ------------------------------
def play_alarm_sound():
    mixer.init()
    mixer.music.load("alarm.mp3")  # Ensure this file is in the same folder
    mixer.music.play(-1)  # -1 loops indefinitely


def stop_alarm_sound():
    mixer.music.stop()


# ------------------------------
# Alarm Trigger Function
# ------------------------------
def trigger_alarm(alarm_details):
    play_alarm_sound()
    show_puzzle_window(alarm_details["puzzle_type"], alarm_details["difficulty"])


# ------------------------------
# Puzzle Window
# ------------------------------
def show_puzzle_window(puzzle_type, difficulty):
    question, correct_answer = generate_puzzle(puzzle_type, difficulty)
    puzzle_window = tk.Toplevel()
    puzzle_window.title("Solve Puzzle to Stop Alarm!")
    puzzle_window.geometry("400x250")
    puzzle_window.config(bg="#f7e6ff")

    tk.Label(puzzle_window, text="🔔 Wake up! Solve this puzzle to stop the alarm 🔔",
             font=("Arial", 12, "bold"), bg="#f7e6ff", wraplength=350).pack(pady=10)
    tk.Label(puzzle_window, text=question, font=("Arial", 14), bg="#f7e6ff").pack(pady=10)

    answer_entry = tk.Entry(puzzle_window, font=("Arial", 12))
    answer_entry.pack(pady=10)

    def check_answer():
        user_answer = answer_entry.get().strip()
        if user_answer == correct_answer:
            stop_alarm_sound()
            messagebox.showinfo("Success 🎉", "Correct! Alarm stopped.")
            puzzle_window.destroy()
        else:
            messagebox.showerror("Wrong!", "Incorrect answer. Try again!")

    tk.Button(puzzle_window, text="Submit Answer", font=("Arial", 12),
              bg="#a366ff", fg="white", command=check_answer).pack(pady=10)


# ------------------------------
# Alarm Monitor Thread
# ------------------------------
def monitor_time(alarm_details):
    while True:
        current_time = datetime.now().strftime("%H:%M")
        if current_time == alarm_details["time"]:
            trigger_alarm(alarm_details)
            break
        time.sleep(1)


# ------------------------------
# UI Setup
# ------------------------------
root = tk.Tk()
root.title("🕒 Smart Alarm with Puzzle Solving")
root.geometry("400x400")
root.config(bg="#d9b3ff")

tk.Label(root, text="Set Alarm Time (HH:MM)", font=("Arial", 12, "bold"), bg="#d9b3ff").pack(pady=5)
alarm_time_entry = tk.Entry(root, font=("Arial", 12))
alarm_time_entry.pack(pady=5)

tk.Label(root, text="Select Puzzle Type", font=("Arial", 12, "bold"), bg="#d9b3ff").pack(pady=5)
puzzle_type_var = tk.StringVar(value="Math")
tk.OptionMenu(root, puzzle_type_var, "Math", "Logic").pack(pady=5)

tk.Label(root, text="Select Difficulty", font=("Arial", 12, "bold"), bg="#d9b3ff").pack(pady=5)
difficulty_var = tk.StringVar(value="Easy")
tk.OptionMenu(root, difficulty_var, "Easy", "Medium", "Hard").pack(pady=5)


def save_alarm():
    alarm_time = alarm_time_entry.get().strip()
    if not alarm_time:
        messagebox.showwarning("Warning", "Please enter a valid alarm time (HH:MM)")
        return

    alarm_details = {
        "time": alarm_time,
        "puzzle_type": puzzle_type_var.get(),
        "difficulty": difficulty_var.get()
    }

    threading.Thread(target=monitor_time, args=(alarm_details,), daemon=True).start()
    messagebox.showinfo("Alarm Set", f"Alarm set for {alarm_time}\nPuzzle: {alarm_details['puzzle_type']} ({alarm_details['difficulty']})")


tk.Button(root, text="Save Alarm", font=("Arial", 14, "bold"),
          bg="#9933ff", fg="white", command=save_alarm).pack(pady=20)

root.mainloop()
