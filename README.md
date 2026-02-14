# session-7
A beginner-friendly Python Hangman game using loops, conditionals, lists, and the random module with ASCII art visualization.
# 🐍 Hangman Game (Python)

## 📖 Overview

This is a simple console-based Hangman game built using Python.  
The player must guess the correct letters to reveal the hidden word before running out of lives.

The game includes ASCII art stages that visually represent the hangman progress.

This project is designed for beginners to practice Python fundamentals.

---

## 🎮 How to Play

1. Run the Python script.
2. The program randomly selects a word.
3. Guess one letter at a time.
4. If the guess is wrong, you lose one life.
5. The game ends when:
   - You guess the full word (Win 🎉)
   - You run out of lives (Lose ❌)
6. You can choose to play again after the game ends.

---

## 🧠 Concepts Used

- `while` loops
- Nested loops
- Conditional statements (`if`, `elif`, `else`)
- Lists
- String manipulation
- `random.choice()`
- Game state control
- ASCII art display

---

## 💻 Features

- Random word selection
- Visual hangman stages
- Letter tracking system
- Win/Lose detection
- Replay option

---

## 💻 Full Code

```python
import random

Hangman = r"""
 _
| |
| |__   __ _ _ __   __ _ _ __ ___   __ _ _ __
| '_ \ / ' | ' \ / ' | ' ' _ \ / ' | ' \
| | | | (| | | | | (| | | | | | | (_| | | | |
|| ||\,|| ||\, || || ||\,|| |_|
                    __/ |
                   |_/
"""

stages = [
r"""
 ____
|/   |
|
|
|
|
|
|_____
""",
r"""
 ____
|/   |
|   (_)
|
|
|
|
|_____
""",
r"""
 ____
|/   |
|   (_)
|    |
|    |
|
|
|_____
""",
r"""
 ____
|/   |
|   (_)
|   \|
|    |
|
|
|_____
""",
r"""
 ____
|/   |
|   (_)
|   \|/
|    |
|   /
|
|_____
""",
r"""
 ____
|/   |
|   (_)
|   \|/
|    |
|   / \
|
|_____
"""
]

while True:

    print(Hangman)
    hati = 0

    list_kata = ["dinding", "ac", "pintu", "papan tulis"]
    pilih_kata = random.choice(list_kata)

    place_horder = ""
    jumlah_huruf = len(pilih_kata)
    for posisi in range(jumlah_huruf):
        place_horder += "_"

    print(place_horder)

    game_over = False
    huruf_benar = []

    while not game_over:
        menebak = input("Tebak huruf ini: ").lower()

        display = ""
        for huruf in pilih_kata:
            if huruf == menebak:
                display += huruf
                huruf_benar.append(menebak)
            elif huruf in huruf_benar:
                display += huruf
            else:
                display += "_"

        print(display)

        if menebak not in pilih_kata:
            hati += 1
            if hati == 5:
                game_over = True
                print("You Lose ❌")

        if "_" not in display:
            game_over = True
            print("Kamu Menang 🎉")

        print(stages[hati])

    ulang = input("\nMau main lagi? (y/n): ").lower()
    if ulang != "y":
        print("Terima kasih sudah bermain ☺️👋")
        break
```

---

## 🛠 Requirements

- Python 3.x

---

## 👤 Author

Andrian Wijaya

---

## 📜 License

This project is created for educational purposes.
