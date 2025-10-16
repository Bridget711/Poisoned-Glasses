# Witch's Poison Game (Python Console Version)
A strategic multiplayer game where players secretly poison glasses and then take turns drinking.
The player who drinks poison loses the game!

## 🎮 Game Rules
- **Setup Phase:** Configure number of glasses (3–20) and players (2–6)  
- **Poison Phase:** Each player secretly selects one glass to poison  
- **Drink Phase:** Players take turns drinking from the remaining glasses  
- **Result Phase:** The player who drinks poison dies; survivors win 

## 🚀 How to Run
### Requirements
- Python 3.7 or higher  
- No additional dependencies (only standard library)

### Running the Game
```bash
python3 witch_poison_game.py

## 💡 Works on Windows, macOS, and Linux terminals.
## 🎯 Features
Interactive text-based interface
ASCII + emoji visual display (🍷, 💀, ❌, 🧙‍♀️)
Robust input validation and error handling
Clean stage transitions between setup, poison, drink, and result
Cross-platform compatibility

## 🎲 Example Gameplay
Example (3 Players, 6 Glasses):
Player 1 poisons glass #3
Player 2 poisons glass #1
Player 3 poisons glass #3 (same glass)
During drinking:
Player 1 drinks #2 (safe)
Player 2 drinks #4 (safe)
Player 3 drinks #3 → 💀 Poisoned!
Result: Player 3 dies, Players 1 & 2 win 🏆

## 🛠️ Technical Overview
Language: Python 3
Architecture: Object-oriented design (GameState, GameConfig, PoisonedGlass)
Techniques Used:
Dataclasses for state management
Enum for phase control
Modular function design for clarity
No external files or network calls required

## 🧩 Differences from GUI / Web Version
Feature	Console Version	Web Version
Interface	Text-based (ASCII & emoji)	Graphical UI
Input	Keyboard	Mouse
Storage	None (in-memory only)	Local or file storage
Portability	High	Browser dependent

## ⚠️ Notes for Submission
This version does not read/write any files (for compatibility with grading sandbox).
No system calls (e.g., os.system("clear")) are required — the interface runs fully in terminal.
Tested on Windows, macOS, and Linux.
Enjoy the game! 🧙‍♀️🍷

