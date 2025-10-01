# EntropyX

EntropyX is a simple command-line tool to calculate the Shannon entropy of passwords and assess their strength. It provides both a textual strength classification and a visual ASCII-based representation of password entropy.

---

## Features

* **Password entropy calculation**: Computes the Shannon entropy in bits for a given password.
* **Strength classification**: Classifies passwords as Very Weak, Weak, Reasonable, Strong, or Very Strong based on their entropy.
* **ASCII visual chart**: Displays a progress bar to visualize password strength.
* **Command-line interface**: Supports passing a password directly via a flag for quick checks.
* **Exit option**: Provides a flag to exit immediately if needed.

---

## Installation

1. Ensure you have Python 3 installed.
2. Install required dependencies (if not already installed):

```bash
pip install colorama
```

3. Clone or download the repository to your local machine.

---

## Usage

Run EntropyX from the command line:

```bash
python main.py -p "YourPasswordHere"
```

Example:

```bash
python main.py -p "Lemon007*"
```

Output:

```
<ASCII Banner>
Welcome to EntropyX - A tool to check the strength of your password!

Lemon007* is very weak
[████----------------] 26.53 bits
```

Optional exit flag:

```bash
python main.py --exit
```

This will print `Exiting now...` and terminate the program immediately.

---

## How it works

1. **Shannon Entropy Calculation**:

   * Measures the unpredictability of the password by analyzing character frequency.
   * Higher entropy indicates stronger passwords.

2. **Strength Classification**:

   * Maps the calculated entropy to categories: Very Weak, Weak, Reasonable, Strong, Very Strong.

3. **ASCII Visualization**:

   * Shows a progress bar representing the password’s entropy relative to a maximum entropy of 128 bits.

---

## Notes

* Longer and more complex passwords generally produce higher entropy.
* This tool provides an estimate of password strength and should be used as a guide for creating stronger passwords.

---

