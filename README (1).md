# Guess the Number 🎯

A simple command-line number guessing game written in Python. The program picks a random number, and you try to guess it. After each guess, you get a hint until you get it right.

## How It Works

1. The program picks a random number between 1 and 100.
2. You enter your guess.
3. If your guess is **lower** than the secret number, it says: `Try higher!`
4. If your guess is **higher** than the secret number, it says: `Try lower!`
5. If your guess matches, it says: `Correct Guess!` and the game ends.

## Requirements

- Python 3.6 or above
- No external libraries needed (uses the built-in `random` module)

## Installation

```bash
git clone https://github.com/<your-username>/guess-the-number.git
cd guess-the-number
```

## Usage

```bash
python guess_number.py
```

## Example Gameplay

```
Guess the number between 1 and 100
Enter your guess: 50
Try higher!
Enter your guess: 75
Try lower!
Enter your guess: 63
Correct Guess!
```

## Sample Code

```python
import random

secret = random.randint(1, 100)

print("Guess the number between 1 and 100")

while True:
    guess = int(input("Enter your guess: "))

    if guess < secret:
        print("Try higher!")
    elif guess > secret:
        print("Try lower!")
    else:
        print("Correct Guess!")
        break
```

## Concepts Used

- `random` module
- `while` loops
- `if / elif / else` conditions
- User input and type conversion

## Future Improvements

- Count the number of attempts
- Add difficulty levels (easy, medium, hard)
- Handle invalid input (non-numbers) with `try/except`
- Add a "play again" option

## License

This project is open source and available under the [MIT License](LICENSE).
