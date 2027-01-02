# SEJ Simple Calculator

A simple desktop calculator app built with Python and Tkinter by **SEJ**.

It performs the four basic arithmetic operations:
- Addition (`+`)
- Subtraction (`-`)
- Multiplication (`×`)
- Division (`÷`)

## Features
- Clean desktop GUI (no terminal needed to use the calculator)
- Button and keyboard input support
- Clear (`C`) and backspace (`⌫`) controls
- Decimal number support
- Error handling (invalid expressions and division by zero)
- Signed by **SEJ** in the app UI and project files

## Image

<img width="466" height="675" alt="image" src="https://github.com/user-attachments/assets/446f1fba-30fd-4a46-948f-087cf962e60c" />

## Skills Demonstrated
- Variables
- Functions
- User input (GUI buttons and keyboard events)
- Conditionals
- Error handling

## Requirements
- Python 3.8+ (Tkinter is included with most standard Python installations on Windows)
- No third-party packages are needed to run the calculator

## Installation
1. Make sure Python 3.8+ is installed. Check with:
   ```bash
   python --version
   ```
2. Download or clone this repository:
   ```bash
   git clone https://github.com/<your-username>/sej-simple-calculator.git
   cd sej-simple-calculator
   ```
3. No `pip install` is required to run the app — Tkinter comes with Python.

## Usage
Run the app from the project folder:
```bash
python calculator.py
```

Use the on-screen buttons or your keyboard:
- **Digits / decimal point:** `0`–`9`, `.`
- **Operators:** `+`, `-`, `*` (×), `/` (÷)
- **Calculate:** `Enter` or `=`
- **Clear:** `C` or `Esc`
- **Backspace:** `BackSpace`
- **Operator precedence:** multiplication and division are evaluated before addition and subtraction
- **Division by zero** and invalid expressions are handled with a clear error message

## Build as a Windows App (.exe)
Package the project into a standalone Windows executable using PyInstaller.

1. Install PyInstaller:
   ```bash
   python -m pip install pyinstaller
   ```
2. Build the executable:
   ```bash
   python -m PyInstaller --onefile --windowed --name SEJ-Calculator calculator.py
   ```
3. Find your app in:
   - `dist/SEJ-Calculator.exe`

Build artifacts (`build/`, `dist/`, `*.spec`, `__pycache__/`) are excluded from Git via `.gitignore`.

## Testing
The calculator passed 21 manual/automated checks covering addition, subtraction, multiplication, division, decimals, keyboard input, backspace, clear, operator precedence, negative numbers, and division by zero.

## Project Structure
```text
Calculator/
├── calculator.py      # Main calculator app (GUI)
├── README.md          # Project documentation
├── LICENSE            # MIT License (© 2027 SEJ)
└── .gitignore         # Git ignore rules
```

## Publish to GitHub
```bash
git init
git add .
git commit -m "Initial commit: SEJ Simple Calculator"
git branch -M main
git remote add origin https://github.com/<your-username>/sej-simple-calculator.git
git push -u origin main
```

## Author
**SEJ**  
© 2027 SEJ
