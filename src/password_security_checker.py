
import tkinter as tk
from tkinter import ttk
import string
import secrets


# Common password dictionary
COMMON_PASSWORDS = {
    "password",
    "password123",
    "123456",
    "12345678",
    "123456789",
    "qwerty",
    "qwerty123",
    "admin",
    "admin123",
    "letmein",
    "welcome",
    "abc123",
    "111111",
    "iloveyou",
    "monkey",
    "football",
    "1234567890"
}


# Check the five password security requirements
def check_password(password):
    return {
        "length": len(password) >= 12,
        "uppercase": any(c.isupper() for c in password),
        "lowercase": any(c.islower() for c in password),
        "number": any(c.isdigit() for c in password),
        "special": any(c in string.punctuation for c in password)
    }


# Check if the password is commonly used
def is_common_password(password):
    return password.lower() in COMMON_PASSWORDS


# Check for predictable patterns
def has_common_pattern(password):
    patterns = [
        "1234", "abcd", "qwerty",
        "password", "admin", "1111",
        "0000", "4321"
    ]

    return any(
        pattern in password.lower()
        for pattern in patterns
    )


# Calculate password strength
def calculate_strength(password):
    results = check_password(password)
    score = sum(results.values())

    if not password:
        return "No Password", 0, "gray"

    if is_common_password(password):
        return "Weak", 20, "red"

    if len(password) < 8:
        return "Weak", 20, "red"

    if score <= 2:
        return "Weak", 20, "red"

    if has_common_pattern(password):
        return "Medium", 60, "orange"

    if not results["length"]:
        return "Medium", 60, "orange"

    if score == 3:
        return "Medium", 60, "orange"

    elif score == 4:
        return "Good", 80, "blue"

    else:
        return "Strong", 100, "green"


# Personalized password security coach
def security_coach(password):
    results = check_password(password)
    suggestions = []

    if not results["length"]:
        suggestions.append(
            "Use at least 12 characters."
        )

    if not results["uppercase"]:
        suggestions.append(
            "Add an uppercase letter."
        )

    if not results["lowercase"]:
        suggestions.append(
            "Add a lowercase letter."
        )

    if not results["number"]:
        suggestions.append(
            "Add at least one number."
        )

    if not results["special"]:
        suggestions.append(
            "Add a special character such as ! or @."
        )

    if is_common_password(password):
        suggestions.append(
            "Avoid commonly used passwords."
        )

    if has_common_pattern(password):
        suggestions.append(
            "Avoid predictable patterns like 1234."
        )

    if not suggestions:
        suggestions.append(
            "Great! Your password meets all five requirements."
        )
        suggestions.append(
            "Always use a unique password for each account."
        )

    return suggestions


# Analyze the password
def analyze_password(event=None):
    password = password_entry.get()

    if not password:
        strength_label.config(
            text="Enter a password",
            fg="gray"
        )
        progress_bar["value"] = 0

        for label in requirement_labels.values():
            label.config(fg="gray")

        coach_text.config(
            text="Enter a password to receive feedback."
        )
        return

    results = check_password(password)

    strength, percentage, color = calculate_strength(password)

    strength_label.config(
        text=f"Password Strength: {strength}",
        fg=color
    )

    style.configure(
        "Strength.Horizontal.TProgressbar",
        background=color
    )

    progress_bar["value"] = percentage

    # Update security requirements
    for requirement, passed in results.items():
        if passed:
            requirement_labels[requirement].config(
                fg="green"
            )
        else:
            requirement_labels[requirement].config(
                fg="red"
            )

    # Display personalized suggestions
    suggestions = security_coach(password)

    coach_text.config(
        text="\n".join(
            "- " + suggestion
            for suggestion in suggestions
        )
    )


# Generate a secure random password
def generate_password():
    characters = (
            string.ascii_letters
            + string.digits
            + string.punctuation
    )

    while True:
        password = "".join(
            secrets.choice(characters)
            for _ in range(16)
        )

        if (
                all(check_password(password).values())
                and not is_common_password(password)
                and not has_common_pattern(password)
        ):
            break

    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)

    analyze_password()


# Show or hide the password
def toggle_password():
    if show_password.get():
        password_entry.config(show="")
    else:
        password_entry.config(show="*")


# Clear and reset the program
def clear_password():
    password_entry.delete(0, tk.END)

    strength_label.config(
        text="Password Strength: Not Checked",
        fg="gray"
    )

    progress_bar["value"] = 0

    for label in requirement_labels.values():
        label.config(fg="gray")

    coach_text.config(
        text="Enter a password to receive feedback."
    )


# Create the main application window
root = tk.Tk()
root.title("Password Security Checker")
root.geometry("700x750")
root.configure(bg="#F0F4F8")


# Application title
title_label = tk.Label(
    root,
    text="Password Security Checker",
    font=("Arial", 26, "bold"),
    bg="#F0F4F8",
    fg="#172B4D"
)

title_label.pack(pady=20)


# Application description
description_label = tk.Label(
    root,
    text="Test your password and improve your cybersecurity.",
    font=("Arial", 13),
    bg="#F0F4F8",
    fg="#333333"
)

description_label.pack(pady=5)


# Password input label
input_label = tk.Label(
    root,
    text="Enter Your Password:",
    font=("Arial", 14, "bold"),
    bg="#F0F4F8",
    fg="#172B4D"
)

input_label.pack(pady=10)


# Password input box
password_entry = tk.Entry(
    root,
    font=("Arial", 18),
    width=30,
    show="*",
    bg="white",
    fg="black"
)

password_entry.pack(pady=5)

# Analyze password while typing
password_entry.bind(
    "<KeyRelease>",
    analyze_password
)


# Show password checkbox
show_password = tk.BooleanVar()

show_checkbox = tk.Checkbutton(
    root,
    text="Show Password",
    variable=show_password,
    command=toggle_password,
    bg="#F0F4F8",
    fg="#172B4D"
)

show_checkbox.pack(pady=5)


# Analyze password button
check_button = tk.Button(
    root,
    text="Check Password",
    font=("Arial", 14, "bold"),
    command=analyze_password,
    width=22
)

check_button.pack(pady=10)


# Password strength label
strength_label = tk.Label(
    root,
    text="Password Strength: Not Checked",
    font=("Arial", 18, "bold"),
    fg="gray",
    bg="#F0F4F8"
)

strength_label.pack(pady=10)


# Password strength progress bar
style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Strength.Horizontal.TProgressbar",
    troughcolor="#D9E2EC",
    background="gray"
)

progress_bar = ttk.Progressbar(
    root,
    style="Strength.Horizontal.TProgressbar",
    orient="horizontal",
    length=450,
    mode="determinate",
    maximum=100
)

progress_bar.pack(pady=10)


# Security requirements section
requirements_title = tk.Label(
    root,
    text="Password Security Requirements",
    font=("Arial", 16, "bold"),
    bg="#F0F4F8",
    fg="#172B4D"
)

requirements_title.pack(pady=10)


requirements = {
    "length": "At least 12 characters",
    "uppercase": "At least one uppercase letter",
    "lowercase": "At least one lowercase letter",
    "number": "At least one number",
    "special": "At least one special character"
}

requirement_labels = {}

for key, description in requirements.items():
    label = tk.Label(
        root,
        text=description,
        font=("Arial", 12),
        bg="#F0F4F8",
        fg="gray"
    )

    label.pack()

    requirement_labels[key] = label


# Personalized security coach section
coach_title = tk.Label(
    root,
    text="Personalized Security Coach",
    font=("Arial", 16, "bold"),
    bg="#F0F4F8",
    fg="#172B4D"
)

coach_title.pack(pady=15)


coach_text = tk.Label(
    root,
    text="Enter a password to receive feedback.",
    font=("Arial", 12),
    bg="#F0F4F8",
    fg="#333333",
    wraplength=550,
    justify="left"
)

coach_text.pack(pady=5)


# Button container
button_frame = tk.Frame(
    root,
    bg="#F0F4F8"
)

button_frame.pack(pady=20)


# Generate password button
generate_button = tk.Button(
    button_frame,
    text="Generate Secure Password",
    font=("Arial", 12, "bold"),
    command=generate_password
)

generate_button.pack(
    side="left",
    padx=10
)


# Clear button
clear_button = tk.Button(
    button_frame,
    text="Clear Password",
    font=("Arial", 12, "bold"),
    command=clear_password
)

clear_button.pack(
    side="left",
    padx=10
)


# Start the application
root.mainloop()

