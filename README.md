# Resume-Analyzer-tkinter
A Python Tkinter desktop app that analyzes resumes, extracts key information, and helps evaluate candidate profiles.

# 📄 Resume Analyzer

A simple Python desktop application built with **Tkinter** that analyzes a resume against a job description and identifies relevant, matched, and missing skills.

This project is designed to demonstrate practical **Python programming, GUI development, string processing, and basic resume-job matching**.

## ✨ Features

* 📝 Resume text input
* 💼 Job description input
* 🔍 Automatic skill detection
* ✅ Matched skills detection
* ❌ Missing skills detection
* 📊 Resume match score
* 🖥️ Simple Tkinter desktop interface
* ⚙️ Customizable skill list

## 🛠️ Technologies Used

* **Python 3.x**
* **Tkinter** — GUI development
* **Python Standard Library** — text processing and application logic

No external Python packages are required.

## 📋 Requirements

* Python 3.x
* Tkinter

Tkinter is included with most Python installations.

### Linux

If Tkinter is not installed:

```bash
sudo apt-get install python3-tk
```

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/<your-username>/resume-analyzer.git
```

Move into the project directory:

```bash
cd resume-analyzer
```

Run the application:

```bash
python main.py
```

## 🖥️ Usage

1. Launch the application.
2. Paste the resume text into the **Resume Text** box.
3. Paste the job description into the **Job Description** box.
4. Click **CHECK RESUME**.
5. View the analysis results:

   * **Resume Score**
   * **Matched Skills**
   * **Missing Skills**

### Example

**Resume:**

```text
Python, SQL, Pandas and Excel
```

**Job Description:**

```text
Python, SQL, Pandas, Excel, Power BI and Tableau
```

**Result:**

```text
Resume Score: 66.67%

Matched Skills:
✓ Python
✓ SQL
✓ Pandas
✓ Excel

Missing Skills:
✗ Power BI
✗ Tableau
```

## ⚙️ How It Works

The application maintains a list of skills and checks whether each skill is present in the resume and job description.

```python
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
```

The text is converted to lowercase before comparison, making the matching case-insensitive.

The application then:

```text
Resume + Job Description
          ↓
    Skill Detection
          ↓
   Skill Comparison
       ↙       ↘
   Matched     Missing
       \         /
        ↓       ↓
       Resume Score
```

## 📊 Score Calculation

The score is based on the number of job-required skills found in the resume.

```text
Score =
(Matched Skills / Required Skills) × 100
```

For example:

```text
Required Skills = 6
Matched Skills  = 4

Score = (4 / 6) × 100
      = 66.67%
```

## 🔧 Customization

You can modify the `skills` list in the Python file to add or remove skills.

```python
skills = [
    "python",
    "sql",
    "excel",
    "power bi",
    "tableau"
]
```

This makes the application easy to customize for different job roles.

## ⚠️ Limitations

* Uses keyword-based skill matching.
* Does not understand skill synonyms or context.
* The skill list must be maintained manually.
* Resume content currently needs to be entered/pasted into the application.
* The score is based only on detected skills.

## 🔮 Future Improvements

* PDF/DOCX resume upload
* Better skill and keyword matching
* Resume information extraction
* Resume recommendations
* Advanced NLP-based matching
* Export analysis results

## 🎯 Learning Outcomes

This project helped me practice:

* Python functions
* Lists and loops
* Conditional statements
* String manipulation
* Tkinter GUI development
* Text comparison
* Basic data analysis logic
* Building a practical Python application

## 📜 License

This project is licensed under the **MIT License**.

## 👨‍💻 Author

**Kishore Kumar**

Aspiring Data Analyst | Python | SQL | Excel | Power BI | Tableau

📍 Coimbatore, Tamil Nadu, India

---

⭐ If you find this project useful, consider giving the repository a star.
