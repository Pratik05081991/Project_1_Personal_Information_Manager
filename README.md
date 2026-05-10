# 🙂 Personal Information Display Program

A beginner-friendly Python project that demonstrates core programming concepts — variables, user input, string formatting, and basic input validation — through a simple personal info display program.

---

## 📌 Project Overview

This is a **complete Python console application** that:
- Stores personal information using variables
- Collects additional details through user input
- Validates the input before accepting it
- Displays everything in a clean, formatted output

---

## 🚀 Features

- ✅ Static variables for name, age, city, and hobby
- ✅ Interactive input for favourite food and favourite color
- ✅ Input validation (empty check + letters-only check for color)
- ✅ Nicely formatted output with sections and separators
- ✅ Age-to-months calculation
- ✅ Welcome and goodbye messages
- ✅ Well-commented code for easy learning

---

## 🛠️ Tech Stack

| Tool | Details |
|------|---------|
| Language | Python 3.x |
| Concepts | Variables, Input/Output, f-strings, Functions, Loops, Validation |
| IDE | Any (VS Code recommended) |

---

## 📁 Project Structure

```
personal-info-program/
│
├── personal_info.py   # Main Python program
└── README.md          # Project documentation (this file)
```

---

## ▶️ How to Run

### Prerequisites
Make sure Python 3 is installed on your system.

```bash
python --version
# or
python3 --version
```

### Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/personal-info-program.git
   ```

2. **Navigate into the project folder**
   ```bash
   cd personal-info-program
   ```

3. **Run the program**
   ```bash
   python personal_info.py
   # or on Mac/Linux
   python3 personal_info.py
   ```

---

## 💻 Sample Output

```
==================================================
   WELCOME TO THE PERSONAL INFO PROGRAM 🙂
==================================================

Please answer a couple of quick questions:

  🍽️  What is your favourite food? Biryani
  🎨  What is your favourite color? Blue

==================================================
         📋  YOUR PERSONAL INFORMATION
==================================================

  👤  BASIC DETAILS
  ------------------------------
  Name    : Pratik Sathe
  Age     : 33 years (396 months)
  City    : Mumbai

  🌟  INTERESTS & PREFERENCES
  ------------------------------
  Hobby          : Data Analytics & Power BI
  Favourite Food: Biryani
  Favourite Color: Blue

==================================================

  👋  Thanks for using the program, Pratik!
  Have a great day! 🚀
==================================================
```

---

## 🧠 Concepts Covered

| Concept | Where Used |
|--------|-----------|
| Variables & Data Types | `name`, `age`, `city`, `hobby` |
| User Input | `input()` for food and color |
| Input Validation | `while` loop + `.isalpha()` check |
| String Methods | `.strip()`, `.title()`, `.split()` |
| f-strings | All `print()` output statements |
| Functions | `display_welcome()`, `get_non_empty_input()`, `main()` |
| Calculations | `age * 12` for age in months |
| Entry Point Guard | `if __name__ == "__main__"` |

---

## 📚 What I Learned

- How to use variables with appropriate data types
- How to take and validate user input in Python
- How to format strings using f-strings for clean output
- How to structure a Python program using functions
- How to write meaningful comments for readable code

---

## 🔮 Future Enhancements

- [ ] Save output to a `.txt` file
- [ ] Add more fields (email, phone, profession)
- [ ] Build a GUI version using `tkinter`
- [ ] Store multiple profiles and display them as a list

---

## 👤 Author

**Pratik Sathe**  
Data Analysis Manager | Python, SQL, Power BI, Advanced Excel Specialist
📍 Mumbai, India  
🔗 [GitHub Profile](https://github.com/Pratik05081991)

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
