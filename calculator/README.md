# Python Calculator (Tkinter)

A simple desktop calculator built with Python's built-in `tkinter` GUI library. Besides standard arithmetic, it supports a few extra operations: modulus, average, and percentage.

## Features
- Standard arithmetic: addition, subtraction, multiplication, division
- **Modulus (`%`)** — enter an expression like `10%3` and press the `%` button to get the remainder
- **Average (`AVG`)** — enter `sum/count` (e.g. `50/5`) and press `AVG` to get the average
- **Percentage (`%P`)** — enter `num/total` (e.g. `25/200`) and press `%P` to get the percentage
- Clear (`C`) button to reset the input
- Light pink themed UI

## Screenshot
![Calculator Screenshot](screenshots.png)

## Installation & Usage
you can download the code and run in vs code or any editor 

## How the Special Operations Work
Unlike a typical calculator, the modulus, average, and percentage buttons here don't operate on the result of a prior calculation — they parse the raw text currently in the display:

| Button | Expected input format | Example | Result |
|--------|----------------------|---------|--------|
| `%`    | `n1%n2`               | `10%3`  | `1` (remainder) |
| `AVG`  | `sum/count`           | `50/5`  | `10.0` |
| `%P`   | `num/total`           | `25/200`| `12.5` (percent) |

Type the numbers and the separating symbol (`%` or `/`) directly using the number/operator buttons, then press the corresponding special button to evaluate.

## Known Limitations
- Uses Python's `eval()` to evaluate standard arithmetic expressions. This is fine for a personal desktop tool but isn't safe for processing untrusted input, so avoid reusing this logic in a web app or anything exposed to external input.
- No keyboard input support yet — all input is via on-screen buttons.
- No support for chaining special operations (e.g. you can't do a modulus and then continue calculating with that result).

## Possible Future Improvements
- Keyboard support (numbers, operators, Enter, Backspace)
- A history panel showing past calculations
- Unit tests for the calculation logic
- Refactor `eval()`-based evaluation to a safer expression parser
