from tkinter import *

# ------------------ Window ------------------
window = Tk()
window.title("PASSWORD ANALYZER")
window.geometry("500x650")
window.resizable(False, False)
window.configure(bg="#0A0A0A")


# ------------------ Function ------------------
def analyzePassword():
    password = passwordEntry.get()

    score = 0
    suggestions = []

    if len(password) >= 8:
        score += 2
    else:
        suggestions.append("• Use at least 8 characters")

    if any(char.isupper() for char in password):
        score += 2
    else:
        suggestions.append("• Add an uppercase letter")

    if any(char.islower() for char in password):
        score += 2
    else:
        suggestions.append("• Add a lowercase letter")

    if any(char.isdigit() for char in password):
        score += 2
    else:
        suggestions.append("• Add a number")

    if any(not char.isalnum() for char in password):
        score += 2
    else:
        suggestions.append("• Add a special character")

    if score <= 4:
        strength = "Weak"
    elif score <= 8:
        strength = "Medium"
    else:
        strength = "Strong"

    resultLabel.config(
        text=f"Password Score: {score}/10\nStrength: {strength}"
    )

    if suggestions:
        suggestionLabel.config(
            text="Suggestions:\n" + "\n".join(suggestions)
        )
    else:
        suggestionLabel.config(
            text="✅ Excellent! Your password meets all requirements."
        )


# ------------------ Heading ------------------
heading = Label(
    window,
    text="Password Analyzer",
    bg="#0A0A0A",
    fg="#22D3EE",
    font=("Arial", 22, "bold")
)
heading.pack(pady=20)


# ------------------ Password Label ------------------
passwordLabel = Label(
    window,
    text="Enter Password",
    bg="#0A0A0A",
    fg="white",
    font=("Arial", 12)
)
passwordLabel.pack()


# ------------------ Password Entry ------------------
passwordEntry = Entry(
    window,
    width=30,
    show="*",
    font=("Arial", 12)
)
passwordEntry.pack(pady=10)


# ------------------ Button ------------------
analyzeButton = Button(
    window,
    text="Analyze Password",
    bg="#8B5CF6",
    fg="white",
    font=("Arial", 12, "bold"),
    command=analyzePassword
)
analyzeButton.pack(pady=20)


# ------------------ Result ------------------
resultLabel = Label(
    window,
    text="Password Score: -/10",
    bg="#0A0A0A",
    fg="white",
    font=("Arial", 14)
)
resultLabel.pack(pady=20)
suggestionLabel = Label(
    window,
    text="",
    bg="#0A0A0A",
    fg="#22D3EE",
    font=("Arial", 11),
    justify="center"
)
suggestionLabel.pack(pady=10)


# ------------------ Run ------------------
window.mainloop()