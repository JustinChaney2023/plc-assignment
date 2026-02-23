# Automata Theory Assignment

A Python implementation of Regular Expression recognition and DFA (Deterministic Finite Automaton) simulation.

## Features

### Q1: Regular Expression Recognition (30 points)
Validates input strings against three regular expression patterns:
1. `a*b+` - Zero or more 'a's followed by one or more 'b's
2. `a(ab)*b` - Starts with 'a', followed by zero or more 'ab' pairs, ends with 'b'
3. `(a+ba)*1*` - Zero or more ('a' or 'ba'), followed by zero or more '1's

### Q2: DFA Implementation (50 points)
Interactive DFA simulator with:
- User input for alphabet set, states, initial state, final states, and transition table
- DFA validation (checks for complete transition function)
- String acceptance testing with step-by-step path tracing
- Formatted transition table display
- ASCII state diagram visualization

### Bonus: GUI Implementation (10 points)
Tkinter-based graphical interface featuring:
- Visual transition table
- Interactive state diagram with circular layout
- String testing with color-coded results

## Requirements

- Python 3.6+
- tkinter (included with standard Python installation)

## Installation & Usage

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/automata-theory-assignment.git
cd automata-theory-assignment

# Run the program
python main.py
```

## Menu Options

1. **Q1: Regular Expression Recognition** - Test strings against regex patterns
2. **Q2: DFA Implementation** - Build and test a DFA interactively
3. **Bonus: DFA with GUI** - Launch the graphical interface
4. **Run All Examples** - See pre-loaded demonstrations
5. **Exit**

## Example DFA

### DFA accepting strings ending with 'b'

**Configuration:**
- Alphabet: {a, b}
- States: {q0, q1}
- Initial State: q0
- Final State: {q1}

**Transition Table:**

| State | a  | b  |
|-------|----|----|
| q0    | q0 | q1 |
| q1    | q0 | q1 |

**Accepted strings:** b, ab, bb, abb, abab, ...

## Project Structure

```
.
├── main.py          # Main program with all implementations
├── README.md        # Project documentation
└── .gitignore       # Git ignore file
```

## Assignment Requirements Met

### Q1: Regular Expression Recognition (30 points)
- [x] Correct implementation of `a*b+` (10 pts)
- [x] Correct implementation of `a(ab)*b` (10 pts)
- [x] Correct implementation of `(a+ba)*1*` (10 pts)

### Q2: DFA Implementation (50 points)
- [x] Prompts for DFA components (5 pts)
- [x] Validates user input (5 pts)
- [x] Determines if data forms a valid DFA (10 pts)
- [x] String acceptance check (10 pts)
- [x] Handles edge cases (10 pts)
- [x] Proper code structure (5 pts)
- [x] Documentation (5 pts)

### Bonus: GUI Implementation (10 points)
- [x] Draws transition table (5 pts)
- [x] Visual DFA representation (5 pts)

## License

This project is for educational purposes.

## Author

[Your Name]
