# GUI-Based Calculator Using Python and PyQt5

## Project Title

Design and Development of a GUI-Based Calculator Using Python and PyQt5

---

## Objective

The objective of this project is to develop a fully functional Graphical User Interface (GUI) based Calculator using Python and the PyQt5 framework. The application performs standard arithmetic operations through an interactive desktop interface.

---

## Features

* Addition
* Subtraction
* Multiplication
* Division
* Decimal Calculations
* Backspace/Delete Functionality
* Clear Screen Option
* Error Handling
* Professional Dark Theme Interface

---

## Technologies Used

* Python 3.x
* PyQt5
* VS Code

---

## Requirements

Install Python and PyQt5 before running the project.

### Install PyQt5

```bash
pip install PyQt5
```

---

## Project Structure

```text
Calculator_Project/
│
├── calculator.py
├── README.md
└── screenshots/
```

---

## How to Run the Project

### Step 1

Open the project folder in VS Code.

### Step 2

Open terminal in VS Code.

```text
Terminal → New Terminal
```

### Step 3

Run the following command:

```bash
python calculator.py
```

If Python is not recognized, use:

```bash
py calculator.py
```

---

## Calculator Functions

| Button | Function         |
| ------ | ---------------- |
| 0–9    | Number Input     |
| +      | Addition         |
| -      | Subtraction      |
| *      | Multiplication   |
| /      | Division         |
| .      | Decimal Point    |
| =      | Calculate Result |
| C      | Clear Screen     |
| ⌫     | Backspace        |

---

## Error Handling

The calculator properly handles:

* Division by zero
* Invalid expressions
* Multiple decimal points
* Empty input
* Invalid operator sequences

Instead of crashing, the application displays error messages.

---

## Testing

| Test Case  | Expected Output |
| ---------- | --------------- |
| 10 + 20    | 30              |
| 50 - 25    | 25              |
| 12 * 5     | 60              |
| 100 / 4    | 25              |
| 5 / 0      | Error Message   |
| 10.5 + 5.5 | 16.0            |

---

## GUI Components Used

* QWidget
* QPushButton
* QLineEdit
* QGridLayout
* QVBoxLayout

---

## Output

The application opens a calculator window with:

* Responsive buttons
* Display screen
* Dark mode interface
* Arithmetic functionality

---

## Conclusion

This project demonstrates the implementation of a GUI-based desktop calculator using Python and PyQt5. It provides practical knowledge of event-driven programming, GUI design, layouts, widgets, and exception handling.

---

## Author

Mansi Kumari Singh