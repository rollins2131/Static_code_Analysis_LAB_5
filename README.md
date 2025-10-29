# 🧠 Static Code Analysis — Lab 5

## 📘 Project Overview
This lab focuses on improving **Python code quality, security, and maintainability** by using three industry-standard static analysis tools:
- **Pylint** – for code quality and logical consistency  
- **Flake8** – for enforcing PEP 8 styling standards  
- **Bandit** – for detecting potential security vulnerabilities  

The exercise was performed on the file **`inventory_system.py`**, analyzed and refactored based on the issues reported by these tools.

---

## ⚙️ Tools Used
| Tool | Purpose |
|------|----------|
| 🧩 **Pylint** | Detects logical and structural issues, checks variable usage, code organization, and docstring quality |
| 🎨 **Flake8** | Ensures PEP 8 compliance — checks indentation, spacing, and line length |
| 🔒 **Bandit** | Identifies security flaws like unsafe functions, insecure file handling, or hard-coded secrets |

---

## 📂 Files in This Repository
| File | Description |
|------|--------------|
| `inventory_system.py` | Final cleaned and refactored Python program |
| `inventory.json` | JSON data file automatically created by the program |
| `pylint_report.txt` | Final Pylint report (Score: 10.00 / 10) |
| `flake8_report.txt` | Final Flake8 report (0 issues) |
| `bandit_report.txt` | Final Bandit report (0 vulnerabilities) |
| `Issues Table.md` | Detailed documentation of issues found and fixes applied |
| `REFLECTION.md` | Reflection on the lab experience and learnings |
| `README.md` | Overview of the project and submission summary |

---

## 🧩 Final Results
| Tool | Result | Status |
|------|---------|--------|
| **Pylint** | 10.00 / 10 | ✅ Passed |
| **Flake8** | 0 Issues | ✅ Passed |
| **Bandit** | 0 Vulnerabilities | ✅ Passed |

---

## 🧹 Summary of Fixes
- Added comprehensive **docstrings** to all functions  
- Removed use of **global statements**  
- Replaced `eval()` with secure, safe logic  
- Implemented **`with open()`** context managers for file handling  
- Removed **mutable default arguments (`logs=[]`)**  
- Fixed all **line-length (E501)** and **whitespace** issues  
- Converted line endings from **CRLF → LF**  
- Ensured a **single final newline** at EOF  
- Verified safe encoding using `encoding="utf-8"`

---

## 🧠 Learning Outcomes
- Gained hands-on experience using **Pylint**, **Flake8**, and **Bandit**  
- Understood the importance of static code analysis in maintaining software quality  
- Learned how to identify and fix common Python code smells  
- Improved awareness of **secure coding practices** and **PEP 8** compliance  
- Achieved **perfect code quality metrics**

---

## ▶️ How to Run the Analysis

```bash
# Run the main program
python inventory_system.py

# Run Pylint analysis
pylint inventory_system.py > pylint_report.txt

# Run Flake8 analysis
flake8 inventory_system.py > flake8_report.txt

# Run Bandit security scan
bandit -r inventory_system.py > bandit_report.txt
