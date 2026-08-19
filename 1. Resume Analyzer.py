import tkinter as tk

skills = [
    "python",
    "pandas",
    "numpy",
    "matplotlib",
    "seaborn",
    "sql",
    "excel",
    "power bi",
    "tableau"
]

def check_resume():

    resume = resume_box.get("1.0", tk.END).lower()
    job = job_box.get("1.0", tk.END).lower()

    matched = []
    missing = []

    for skill in skills:
        if skill in job:
            if skill in resume:
                matched.append(skill)
            else:
                missing.append(skill)

    total = len(matched) + len(missing)

    if total > 0:
        score = (len(matched) / total) * 100
    else:
        score = 0

    result_box.delete("1.0", tk.END)

    result_box.insert(
        tk.END,
        f"Resume Score: {score:.2f}%\n\n"
    )

    result_box.insert(
        tk.END,
        "MATCHED SKILLS\n"
    )

    if len(matched) > 0:
        for skill in matched:
            result_box.insert(
                tk.END,
                f"✓ {skill.title()}\n"
            )
    else:
        result_box.insert(
            tk.END,
            "No matched skills\n"
        )

    result_box.insert(tk.END, "\n")

    result_box.insert(
        tk.END,
        "MISSING SKILLS\n"
    )

    if len(missing) > 0:
        for skill in missing:
            result_box.insert(
                tk.END,
                f"✗ {skill.title()}\n"
            )
    else:
        result_box.insert(
            tk.END,
            "No missing skills\n"
        )

root = tk.Tk()

root.title("Resume Analyzer")

root.geometry("750x600")

tk.Label(
    root,
    text="Resume Text",
    font=("Arial", 12, "bold")
).pack(pady=5)

resume_box = tk.Text(
    root,
    height=8,
    width=85,
    font=("Arial", 10)
)

resume_box.pack()

tk.Label(
    root,
    text="Job Description",
    font=("Arial", 12, "bold")
).pack(pady=5)

job_box = tk.Text(
    root,
    height=8,
    width=85,
    font=("Arial", 10)
)

job_box.pack()

tk.Button(
    root,
    text="CHECK RESUME",
    command=check_resume,
    font=("Arial", 11, "bold"),
    bg="green",
    fg="white",
    padx=20,
    pady=5
).pack(pady=10)

tk.Label(
    root,
    text="RESULT",
    font=("Arial", 12, "bold")
).pack()

result_box = tk.Text(
    root,
    height=15,
    width=85,
    font=("Arial", 11)
)

result_box.pack()

root.mainloop()