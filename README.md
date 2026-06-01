  ✊✋✌️ Rock Paper Scissors Game

A classic Rock Paper Scissors game against the computer with live score tracking — all in the terminal!

   📋 About

Play as many rounds as you want against the computer, with your score and the computer's score displayed at all times. Type `Q` to quit whenever you're done, and the final result (win/lose/draw) is displayed before exiting.

   ⚙️ How It Works

- You type `rock`, `paper`, or `scissors` (case-insensitive)
- The computer randomly picks one of the three options
- Standard rules apply: Rock beats Scissors, Scissors beats Paper, Paper beats Rock
- Scores are updated live after each round
- Type `Q` to quit and see the final result

   🚀 How to Run

```bash
python rock_paper_scissor.py
```

  Sample Interaction:  
```
Rock Paper Scissors Game    User Score: 0   Computer Score: 0
Type Rock/Paper/Scissors or Q to quit: rock
Computer picked scissors.
You won!
```

   🛠️ Built With

- Python 3
- `random`, `time`, `os` modules

   📁 File Structure

```
Rock-Paper-Scissors-Game/
├── rock_paper_scissor.py
└── .vscode/
```

   💡 Concepts Used

- `random.randint()` for computer choice
- Loops and conditionals
- Score tracking variables
- Input validation
- Screen clearing for cleaner UX

> 🐛   Known bug:   The scissors condition has a small typo (`"scissos"` instead of `"scissors"`) — the computer can never win by scissors beating paper. A good fix-it exercise!

---
 Part of my Python beginner projects series 🐍 
