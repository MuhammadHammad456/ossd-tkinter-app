import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("Edge - User Portal")
root.geometry("460x720")
root.config(padx=20, pady=15)

def clear_fields():
    username.delete(0, tk.END)
    password.delete(0, tk.END)
    remember_var.set(False)
    role_var.set("Student")
    country_combo.current(0)
    age_spin.delete(0, tk.END)
    age_spin.insert(0, "16")
    alert_scale.set(0)
    skills_list.selection_clear(0, tk.END)
    bio_text.delete("1.0", tk.END)
    progress["value"] = 25

def handle_signin():
    user = username.get().strip()
    if user:
        messagebox.showinfo("Welcome", f"Signed in as {user}!")
    else:
        messagebox.showwarning("Input Error", "Please enter a username.")

def handle_signup():
    user = username.get().strip()
    if not user:
        messagebox.showwarning("Input Error", "Please enter a username to register.")
        return
    progress["value"] = 100
    selected_indices = skills_list.curselection()
    selected_skills = [skills_list.get(i) for i in selected_indices]
    skills_summary = ", ".join(selected_skills) if selected_skills else "None"
    messagebox.showinfo(
        "Registration Complete",
        f"Account created for {user}!\n"
        f"Role: {role_var.get()}\n"
        f"Country: {country_combo.get()}\n"
        f"Interests: {skills_summary}",
    )

menu_bar = tk.Menu(root)
file_menu = tk.Menu(menu_bar, tearoff=0)
file_menu.add_command(label="Clear Form", command=clear_fields)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.quit)
menu_bar.add_cascade(label="File", menu=file_menu)

help_menu = tk.Menu(menu_bar, tearoff=0)
help_menu.add_command(
    label="About",
    command=lambda: messagebox.showinfo("About", "Edge App v1.0 - User Portal"),
)
menu_bar.add_cascade(label="Help", menu=help_menu)
root.config(menu=menu_bar)

title = tk.Label(root, text="Edge", font=("Helvetica", 18, "bold"), fg="#1a73e8")
title.pack(pady=5)

tk.Label(root, text="Username:").pack(anchor="w")
username = tk.Entry(root, width=40)
username.pack(pady=(0, 8), fill="x")

tk.Label(root, text="Password:").pack(anchor="w")
password = tk.Entry(root, show="*", width=40)
password.pack(pady=(0, 8), fill="x")

remember_var = tk.BooleanVar()
remember_cb = tk.Checkbutton(root, text="Remember Me", variable=remember_var)
remember_cb.pack(anchor="w", pady=2)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=8)

signin = tk.Button(
    btn_frame,
    text="Sign IN",
    width=15,
    bg="#1a73e8",
    fg="white",
    command=handle_signin,
)
signin.pack(side="left", padx=5)

signup = tk.Button(
    btn_frame,
    text="Sign UP",
    width=15,
    command=handle_signup,
)
signup.pack(side="left", padx=5)

profile_group = tk.LabelFrame(root, text="Profile & Preferences", padx=12, pady=10)
profile_group.pack(fill="both", expand=True, pady=10)

tk.Label(profile_group, text="Account Role:", font=("Arial", 9, "bold")).pack(anchor="w")
role_var = tk.StringVar(value="Student")
role_frame = tk.Frame(profile_group)
role_frame.pack(anchor="w", pady=(0, 8))
for role in ["Student", "Developer", "Instructor"]:
    tk.Radiobutton(role_frame, text=role, variable=role_var, value=role).pack(side="left", padx=5)

tk.Label(profile_group, text="Country:", font=("Arial", 9, "bold")).pack(anchor="w")
country_combo = ttk.Combobox(
    profile_group,
    values=["Pakistan", "United States", "United Kingdom", "Germany", "Canada"],
    state="readonly",
)
country_combo.current(0)
country_combo.pack(fill="x", pady=(0, 8))

tk.Label(profile_group, text="Age:", font=("Arial", 9, "bold")).pack(anchor="w")
age_spin = tk.Spinbox(profile_group, from_=16, to=99, width=10)
age_spin.pack(anchor="w", pady=(0, 8))

tk.Label(
    profile_group,
    text="Weekly Email Alerts (0 = Off, 7 = Daily):",
    font=("Arial", 9, "bold"),
).pack(anchor="w")
alert_scale = tk.Scale(profile_group, from_=0, to=7, orient="horizontal")
alert_scale.set(3)
alert_scale.pack(fill="x", pady=(0, 8))

tk.Label(
    profile_group,
    text="Open Source Interests (Select multiple):",
    font=("Arial", 9, "bold"),
).pack(anchor="w")
skills_list = tk.Listbox(profile_group, selectmode="multiple", height=4, exportselection=False)
for skill in [
    "Python & Tkinter",
    "Git & GitHub",
    "Linux Kernel",
    "Docker & DevOps",
    "Web Development",
]:
    skills_list.insert(tk.END, skill)
skills_list.pack(fill="x", pady=(0, 8))

tk.Label(profile_group, text="Short Bio:", font=("Arial", 9, "bold")).pack(anchor="w")
bio_frame = tk.Frame(profile_group)
bio_frame.pack(fill="x", pady=(0, 8))

bio_scroll = tk.Scrollbar(bio_frame)
bio_scroll.pack(side="right", fill="y")

bio_text = tk.Text(bio_frame, height=3, yscrollcommand=bio_scroll.set)
bio_text.insert("1.0", "Open source enthusiast exploring Python GUIs...")
bio_text.pack(side="left", fill="x", expand=True)
bio_scroll.config(command=bio_text.yview)

tk.Label(root, text="Profile Setup Progress:").pack(anchor="w")
progress = ttk.Progressbar(root, orient="horizontal", length=300, mode="determinate")
progress["value"] = 75
progress.pack(fill="x", pady=5)

root.mainloop()