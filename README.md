# ❌ AI Unbeatable Tic-Tac-Toe ⭕

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/Are-AnirudhReddy06/Tic-Tac-Toe_Python)

An enhanced, robust command-line Tic-Tac-Toe game written in Python featuring difficulty levels, statistics tracking, replay support, and an unbeatable AI driven by a recursive **Minimax algorithm** with alpha-beta pruning.

---

## 🎮 How to Play

The game is played on a 3x3 grid. The grid squares are mapped to numbers `1` through `9` as shown below:

 1 | 2 | 3
 --|---|---
 4 | 5 | 6
 --|---|---
 7 | 8 | 9


1. Choose your symbol (`X` or `O`) and difficulty level (**Easy**, **Medium**, or **Unbeatable**).
2. Type a number from `1-9` to choose your spot and press `Enter`.
3. The computer will analyze the board and make its move.
4. Track your match statistics across multiple rounds and choose to play again when finished!

---

## 🤖 How the AI Works & Features

* **Minimax with Alpha-Beta Pruning:** The AI explores game states efficiently while ensuring optimal decisions.
* **Difficulty Levels:** 
  * *Easy*: Makes random moves with occasional smart plays.
  * *Medium*: Balances random moves and minimax lookahead.
  * *Unbeatable*: Fully utilizes minimax to guarantee the best outcome every time.
* **Match Statistics:** Keeps score of your Wins, Losses, and Draws across sessions.
* **Input Validation & Safety:** Gracefully handles invalid inputs, occupied spots, and interruptions (`Ctrl+C` / `Ctrl+D`).

---

## 🛠️ Requirements & Installation

No external libraries or packages are required to run this game. You only need Python 3 installed on your machine.

1. **Clone or Download** this repository.
2. Open your terminal or command prompt and navigate to the project folder.
3. Run the following command:
   ```bash
   python tictactoe.py
   ```
4. Run unit tests with:
   ```bash
   python test_tictactoe.py
   ```
