import os
from openai import OpenAI
from dotenv import load_dotenv
import tkinter as tk
from tkinter import scrolledtext, messagebox

# Load API key
load_dotenv()
API_KEY = os.getenv("OPENAI_API_KEY")

if not API_KEY:
    raise Exception("❌ ERROR: API key missing. Add it to .env file")

client = OpenAI(api_key=API_KEY)

# AI function
def analyze_job_fit(resume, job_description):
    prompt = f"""
You are an AI Job Matcher. Compare the resume and job description.

Resume:
{resume}

Job Description:
{job_description}

Give:
1. Match % (0-100)
2. Strengths
3. Missing Skills
4. Final Summary
"""

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content


# GUI App
def run_analysis():
    resume = resume_box.get("1.0", tk.END).strip()
    job_desc = job_box.get("1.0", tk.END).strip()

    if not resume or not job_desc:
        messagebox.showerror("Error", "Please paste both resume and job description")
        return

    result_output.delete("1.0", tk.END)
    result_output.insert(tk.END, "Analyzing...\n")

    try:
        result = analyze_job_fit(resume, job_desc)
        result_output.delete("1.0", tk.END)
        result_output.insert(tk.END, result)

    except Exception as e:
        result_output.delete("1.0", tk.END)
        result_output.insert(tk.END, f"❌ Error: {str(e)}")


# Create Window
window = tk.Tk()
window.title("AI Powered Job Matcher")
window.geometry("800x650")
window.configure(bg="#e8f0fe")

title = tk.Label(window, text="AI-Powered Job Market Matcher",
                 font=("Arial", 20, "bold"), bg="#e8f0fe")
title.pack(pady=10)

# Resume box
tk.Label(window, text="Paste Your Resume:", font=("Arial", 12), bg="#e8f0fe").pack()
resume_box = scrolledtext.ScrolledText(window, height=10, width=90)
resume_box.pack(pady=5)

# Job description box
tk.Label(window, text="Paste Job Description:", font=("Arial", 12), bg="#e8f0fe").pack()
job_box = scrolledtext.ScrolledText(window, height=10, width=90)
job_box.pack(pady=5)

# Analyze button
analyze_button = tk.Button(window, text="Analyze Match",
                           font=("Arial", 14, "bold"),
                           bg="#4CAF50", fg="white",
                           command=run_analysis)
analyze_button.pack(pady=15)

# Output box
tk.Label(window, text="AI Result:", font=("Arial", 12), bg="#e8f0fe").pack()
result_output = scrolledtext.ScrolledText(window, height=12, width=90)
result_output.pack(pady=5)

# Run app
window.mainloop()