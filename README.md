# Strafe Listener

A simple Python script that helps with Poxel strafing. When you hold Shift+W, it automatically holds space bar and alternates between A and D keys to simulate a perfect constant strafe, which I've found is the fastest way to move in the game without extra exploits.

## What It Does

- Listens for Shift+W key combination globally (works even when game is focused)
- When Shift+W is held: holds space bar and alternates A/D keys at configurable timing
- Normal W key works fine when Shift isn't held
- You can still manually press A/D keys during strafe if needed
- Simple GUI to see status and adjust timing

## Requirements

- Windows (tested on Windows 10/11)
- Python 3.6 or higher

## Installation

1. Download this repository or just grab the `strafe_listener.py` file

2. Install dependencies:
   - Double-click `install_dependencies.bat`

## Usage

1. Run the script:
   - Double-click `strafe_listener.py` OR
   - Open command prompt in this folder and run: `python strafe_listener.py`

2. Hotkeys:
   - **F2**: Activate the listener (starts active by default)
   - **F3**: Deactivate the listener
   - These work globally, even when your game is focused

3. In your game:
   - Hold **Shift+W** to start the strafe (space bar held + A/D alternating)
   - Release Shift to stop

4. Adjust strafe timing:
   - Use the GUI to change the timing (in milliseconds)
   - Lower = faster alternation, Higher = slower alternation
   - Default is 100ms

## Troubleshooting

**Script won't start:**
- Make sure Python is installed and in your PATH
- Try running `python --version` in command prompt to check

**Hotkeys don't work:**
- Make sure the script is running (check the GUI window)
- Press F2 to activate if it shows "INACTIVE"
- Some games might block global hotkeys, try running as administrator

**Space bar spamming:**
- This shouldn't happen, but if it does, try adjusting the strafe timing
- Make sure you're using the latest version

**Script stops working after releasing Shift+W:**
- If it happens, just restart the script

#### All user-unfixable AND fixable problems should be put into a github issue so I can fix them

## Notes

- The script needs to run as administrator on some systems for global key detection

## License

Do whatever you want with it, I'm not your boss.

