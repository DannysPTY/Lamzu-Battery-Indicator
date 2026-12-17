# LAMZU Battery Tray (Windows)

![Release](https://img.shields.io/github/v/release/DannysPTY/Lamzu-Battery-Indicator)
![Platform](https://img.shields.io/badge/platform-Windows-blue)
![License](https://img.shields.io/github/license/DannysPTY/Lamzu-Battery-Indicator)

<img width="408" height="126" alt="Battery status Icon 2" src="https://github.com/user-attachments/assets/6f8216af-5032-4017-b0b7-a9bc72e5acc7" />


A lightweight Windows system tray utility that displays real-time battery level and charging status for the **LAMZU Pro 1K Receiver** (`0x3554:0xF50D`).

> Inspired by the [lamzu-mouse-battery](https://noctalia.dev/plugins/community/lamzu-mouse-battery) community plugin for Noctalia (Linux).

## Features
- Dynamic numeric battery indicator in the Windows system tray:
  - **Green:** 21% – 100%
  - **Yellow:** 11% – 20%
  - **Red:** 0% – 10%
  - **Gray (`?`):** Mouse asleep or disconnected
- Automatic polling every 60 seconds, plus manual refresh from the right-click context menu.
- No official vendor software required — queries the receiver directly over HID.

## Tested Compatibility
- **LAMZU Pro 1K Receiver** (`VID: 0x3554`, `PID: 0xF50D`, interface `usage_page=0xFF02`, `usage=0x02`).
- Windows 10 / 11 (64-bit).

## Quick Start (Executable)
1. Download `LamzuBattery.exe` from the [Releases](https://github.com/DannysPTY/Lamzu-Battery-Indicator/releases) page.
2. Run it — the battery icon will appear near the clock.
3. *(Optional)* To launch on startup, press `Win + R`, type `shell:startup`, and place a shortcut to the `.exe` inside that folder.

## Run from Source
- Clone the repository: `git clone https://github.com/DannysPTY/Lamzu-Battery-Indicator.git`
- Enter the folder: `cd Lamzu-Battery-Indicator`
- Install dependencies: `pip install -r requirements.txt`
- Run the script: `python lamzu_tray.py` (or `pythonw lamzu_tray.py` to run without a console window).

## Build the `.exe`
`pyinstaller --onefile --noconsole --name LamzuBattery --hidden-import=pystray._win32 lamzu_tray.py`

## License
MIT License
