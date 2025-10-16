# 🧙‍♀️ Witch's Poison Game - Complete Python Implementation

A strategic multiplayer game where players secretly poison glasses and then take turns drinking. The player who drinks poison loses the game!

## 🎮 Game Overview

This is a complete Python implementation of the Witch's Poison game with **both GUI and console interfaces**. All game logic and UI are implemented in pure Python.

### Game Rules
- **Setup Phase**: Configure the number of glasses (3-20) and players (2-6)
- **Poison Phase**: Each player secretly selects a glass to poison (other players should look away)
- **Drink Phase**: Players take turns drinking from glasses
- **Result**: The player who drinks poison loses; surviving players win

## 🚀 Available Versions

### 1. GUI Version (Recommended)
- **File**: `witch_poison_gui.py`
- **Interface**: Graphical user interface using tkinter
- **Features**: 
  - Visual wine glass representations
  - Click-to-interact gameplay
  - Beautiful color-coded interface
  - Modal confirmation dialogs
  - Real-time game state display

### 2. Console Version
- **File**: `witch_poison_game.py`
- **Interface**: Text-based command line interface
- **Features**:
  - ASCII art glass representations
  - Keyboard input interaction
  - Cross-platform screen clearing
  - Emoji-enhanced visual feedback

### 3. Game Launcher
- **File**: `run_game.py`
- **Purpose**: Choose between GUI or console version

## 🛠️ Requirements

### System Requirements
- **Python**: 3.7 or higher
- **Operating System**: Windows, macOS, or Linux
- **GUI Requirements**: tkinter (usually included with Python)

### Dependencies
- **Standard Library Only**: No external packages required!
- All dependencies are part of Python's standard library:
  - `tkinter` (for GUI version)
  - `json` (for configuration saving)
  - `os` (for file operations)
  - `dataclasses` (for data structures)
  - `enum` (for game phases)
  - `math` (for layout calculations)

## 📦 Installation & Running

### Quick Start
```bash
# Clone or download the files to your computer
# Navigate to the game directory
cd /path/to/witch-poison-game

# Option 1: Use the launcher (recommended)
python3 run_game.py

# Option 2: Run GUI version directly
python3 witch_poison_gui.py

# Option 3: Run console version directly
python3 witch_poison_game.py
```

### Make Files Executable (Linux/Mac)
```bash
chmod +x run_game.py
chmod +x witch_poison_gui.py
chmod +x witch_poison_game.py

# Then run with:
./run_game.py
```

## 🎯 Game Features

### Core Gameplay
- ✅ **Complete Game Logic**: All phases implemented (Setup → Poison → Drink → Result)
- ✅ **Multiple Poison Support**: Multiple players can poison the same glass
- ✅ **Input Validation**: Robust error handling and validation
- ✅ **Configuration Persistence**: Saves and loads game settings
- ✅ **Cross-Platform**: Works on Windows, macOS, and Linux

### GUI Version Features
- 🎨 **Visual Glass Display**: Interactive wine glass widgets
- 🖱️ **Mouse Interaction**: Click glasses to poison/drink
- 🎨 **Color Coding**: 
  - Brown: Normal glasses
  - Gray: Unavailable glasses
  - Dark Red: Drunk glasses
  - Purple: Poisoned glasses (revealed at end)
- 💬 **Confirmation Dialogs**: Prevent accidental moves
- 📊 **Real-time Statistics**: Live game state updates
- 🎯 **Hover Effects**: Visual feedback on mouse hover

### Console Version Features
- 🎨 **ASCII Art**: Text-based glass representations
- 🎭 **Emoji Graphics**: Enhanced visual elements
- 🖥️ **Screen Management**: Automatic screen clearing
- ⌨️ **Keyboard Input**: Number-based selection
- 📋 **Clear Instructions**: Step-by-step guidance

## 🎨 Visual Elements

### GUI Version
```
🧙‍♀️ Witch's Poison Game
┌─────────────────────────────────┐
│  🧪 Poison Phase               │
│  Current Player: Player 1       │
│  Poisoned: 0/3                 │
│                                 │
│  ⚠️ OTHER PLAYERS LOOK AWAY!    │
│                                 │
│   1    2    3    4    5         │
│  🍷   🍷   🍷   🍷   🍷        │
│   6    7    8                   │
│  🍷   🍷   🍷                  │
│                                 │
│     [Start Game 🎮]            │
└─────────────────────────────────┘
```

### Console Version
```
============================================================
🧙‍♀️                POISON PHASE                🧙‍♀️
============================================================

Current Player: Player 1
Poisoned: 0/3

⚠️  OTHER PLAYERS SHOULD LOOK AWAY FROM THE SCREEN!

Glasses:

    1   2   3   4   5   6
   🍷  🍷  🍷  🍷  🍷  🍷

Player 1, please select a glass to poison:
Glass number (1-6): 
```

## 🎲 Example Gameplay

### Setup Phase
1. Choose number of glasses (3-20)
2. Choose number of players (2-6)
3. Validate configuration
4. Start game

### Poison Phase
1. **Player 1**: Secretly selects glass #3 to poison
2. **Player 2**: Secretly selects glass #1 to poison  
3. **Player 3**: Secretly selects glass #3 to poison (same glass!)

### Drink Phase
1. **Player 1**: Drinks glass #2 (safe) ✅
2. **Player 2**: Drinks glass #4 (safe) ✅
3. **Player 3**: Drinks glass #3 (poisoned!) 💀

### Result Phase
- **Winner**: Players 1 & 2 survive 🏆
- **Loser**: Player 3 dies from poison 💀
- **Fatal Glass**: Glass #3 (poisoned by Players 1 & 3)
- **Multiple Poison**: Glass #3 contained 2 poisons!

## 📁 File Structure

```
witch-poison-game/
├── run_game.py              # 🚀 Game launcher
├── witch_poison_gui.py      # 🎨 GUI version (tkinter)
├── witch_poison_game.py     # 💻 Console version
├── README_PYTHON_COMPLETE.md # 📖 This documentation
└── witch_poison_config.json # ⚙️ Auto-generated config file
```

## 🔧 Configuration

The game automatically saves your preferences in `witch_poison_config.json`:

```json
{
  "glass_count": 6,
  "player_count": 3
}
```

Settings are loaded automatically on next game start.

## 🎯 Technical Implementation

### Architecture
- **Object-Oriented Design**: Clean class structure
- **Data Classes**: Type-safe game state management
- **Enum-based Phases**: Clear game flow control
- **Modular Components**: Separate GUI widgets and game logic

### GUI Implementation (tkinter)
- **Canvas-based Graphics**: Custom wine glass widgets
- **Event-driven Interface**: Mouse clicks and hover effects
- **Dynamic Layout**: Automatic glass positioning
- **State Management**: Real-time UI updates

### Console Implementation
- **Cross-platform**: Works on all operating systems
- **Input Validation**: Robust error handling
- **Visual Feedback**: ASCII art and emojis
- **Screen Management**: Clean interface updates

## 🚀 Advanced Features

### Multiple Poison Support
- Multiple players can poison the same glass
- Poison effects stack (more dramatic death message)
- Full tracking of who poisoned which glass

### Smart Layout System
- Automatic glass arrangement based on count
- Optimal grid calculations for different glass counts
- Responsive design for various screen sizes

### Comprehensive Error Handling
- Input validation at every step
- Graceful error recovery
- User-friendly error messages
- Keyboard interrupt handling

## 🎪 Customization Options

### Easy Modifications
1. **Colors**: Change color schemes in GUI version
2. **Glass Shapes**: Modify glass drawing in `WineGlassWidget`
3. **Emojis**: Update emoji choices for different themes
4. **Layout**: Adjust grid calculations for different arrangements
5. **Rules**: Modify game logic for variants

### Example Customizations
```python
# Change glass colors
fill_color = "#FF6B6B"  # Red glasses
outline_color = "#4ECDC4"  # Teal outline

# Add sound effects (requires additional library)
import winsound  # Windows only
winsound.Beep(1000, 200)  # Beep on poison

# Custom glass shapes
# Modify the points array in WineGlassWidget.draw()
```

## 🐛 Troubleshooting

### Common Issues

**GUI won't start:**
```bash
# Check if tkinter is installed
python3 -c "import tkinter; print('tkinter is available')"

# On Ubuntu/Debian, install tkinter:
sudo apt-get install python3-tk

# On macOS with Homebrew:
brew install python-tk
```

**Permission denied:**
```bash
# Make files executable
chmod +x *.py
```

**Import errors:**
```bash
# Ensure all files are in the same directory
# Check Python version (requires 3.7+)
python3 --version
```

## 🤝 Contributing

### Enhancement Ideas
- [ ] Add sound effects
- [ ] Implement AI players
- [ ] Add game statistics tracking
- [ ] Create tournament mode
- [ ] Add custom themes
- [ ] Implement network multiplayer
- [ ] Add animation effects
- [ ] Create mobile version

### Code Structure
- Follow existing code style
- Add docstrings to new functions
- Include type hints
- Test on multiple platforms

## 📜 License

This game is provided as-is for educational and entertainment purposes.

---

## 🎉 Enjoy Playing!

**🧙‍♀️ May the best strategist survive the witch's poison! 🍷💀**

### Quick Commands Summary
```bash
# Start the game launcher
python3 run_game.py

# GUI version directly
python3 witch_poison_gui.py

# Console version directly  
python3 witch_poison_game.py
```