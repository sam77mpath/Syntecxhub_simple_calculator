# Command Line Calculator

## Overview
This is a simple, interactive command-line calculator built in Python. It supports basic arithmetic operations: addition, subtraction, multiplication, and division, with input validation and user-friendly error messages using emojis.
Run it in your terminal for quick calculations without needing a GUI app.

## Features
- **Basic Operations**: Add (+), subtract (-), multiply (*), divide (/).
- **Input Validation**: Handles invalid numbers (non-numeric input) and prevents division by zero.
- **Interactive Menu**: Loop-based menu with options to calculate, clear screen (reset), or exit.
- **Error Handling**: Graceful exceptions for invalid operators or math errors.
- **User-Friendly**: Emoji icons for success (✅), errors (❌), clear (🧹), and exit (👋).

## Installation
No external dependencies required—uses only Python's standard library (built-in `input`, `float`, exceptions).

1. Ensure Python 3.x is installed.
2. Save the code as `calculator.py`.
3. Run: `python calculator.py`

## Usage
1. Start the script; the menu appears.
2. Choose `1` for calculation:
   - Enter first number (e.g., 10).
   - Enter operator (+, -, *, /).
   - Enter second number (e.g., 5).
   - View result (e.g., `✅ Result: 15.0`).
3. Choose `2` to clear/reset.
4. Choose `3` to exit.

**Example Session:**
```
=== Command Line Calculator ===
1. Perform Calculation
2. Clear
3. Exit
Choose an option (1/2/3): 1
Enter first number: 20
Enter operator (+, -, *, /): /
Enter second number: 4
✅ Result: 5.0
=== Command Line Calculator ===
...
```

Invalid inputs show: `❌ Invalid number. Please enter a valid number.` or `❌ Error: Cannot divide by zero`.

## Code Structure
- `add`, `subtract`, `multiply`, `divide`: Core operation functions.
- `calculate`: Routes operator to the right function.
- `get_number`: Loops for valid float input.
- `main_menu` and `main`: Handle the loop and options.

## Limitations
- Supports floats but not advanced math (e.g., exponents, trig).
- No history or multi-operation support.
- Terminal-only; no file I/O or GUI.

## License
Public domain—feel free to use, modify, or distribute.