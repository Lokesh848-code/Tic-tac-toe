# System Requirements

## Python Version
- Python 3.6 or higher
- (Tested with Python 3.7+)

## Dependencies
NONE - This is a pure Python implementation with no external dependencies!

## Operating System
- Windows (tested)
- macOS
- Linux
- Any system with Python 3.6+

## Hardware Requirements
- Minimal: ~1MB disk space
- CPU: Any processor (calculation completes in <1 second per move)
- RAM: <10MB

## Installation

### Option 1: Already Have Python?
```bash
cd "path\to\Tic-Tac-Toe\folder"
python tictactoe.py
```

### Option 2: Need to Install Python?
1. Go to https://www.python.org/downloads/
2. Download Python 3.9 or later
3. Run installer
4. **IMPORTANT**: Check "Add python.exe to PATH"
5. Click Install
6. Then run: `python tictactoe.py`

### Option 3: Using conda (if you have Anaconda)
```bash
# Python is already included in conda environments
cd "path\to\Tic-Tac-Toe\folder"
python tictactoe.py
```

## Verify Python Installation

Open command prompt and type:
```bash
python --version
```

Should show: `Python 3.X.X` or later

## Can I Run It?

If you can run this without error:
```bash
python -c "print('Python ready!')"
```

Then you can definitely run the Tic-Tac-Toe game!

## Troubleshooting Installation

### "Python not recognized"
- Python not installed, or
- Not added to PATH - reinstall and check "Add to PATH"
- Try `python3` instead of `python`

### "Command not found"
- Open new Command Prompt window after installing Python
- Make sure you're in the correct directory

### "File not found"
- Download all `.py` files to same folder
- Run from that folder

## IDE/Editor (Optional)

To edit or study the code:
- **VS Code**: https://code.visualstudio.com/ (free)
- **PyCharm**: https://www.jetbrains.com/pycharm/ (free community)
- **Notepad++**: https://notepad-plus-plus.org/ (free)
- **IDLE**: Comes with Python (built-in)

## Running from IDE

### VS Code:
1. Open folder
2. Open `tictactoe.py`
3. Press Ctrl+F5 (or Run > Run Without Debugging)

### PyCharm:
1. Open project folder
2. Right-click `tictactoe.py`
3. Select "Run 'tictactoe'"

### IDLE (built-in):
1. Double-click `tictactoe.py`
2. Click Run (or F5)

## Performance Notes

Expected performance on modern systems:
- **First move**: <1 second (AI evaluates ~30,000 positions)
- **Mid-game moves**: <500ms
- **End-game moves**: <100ms

On slower systems (older CPUs):
- May take 2-3 seconds for first move
- Still very playable

The algorithm is optimized (Alpha-Beta Pruning), so performance is good even on modest hardware.

## No Installation Needed!

This is a portable pure-Python solution:
- No installation required beyond Python
- Can run from any folder
- No configuration files needed
- Just: `python tictactoe.py`

Ready to go! 🎮
