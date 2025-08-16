# Password Cracking Demonstration Project

This project demonstrates a complete password cracking scenario with three interconnected applications:

1. **Password Game** - A simple password verification program
2. **Brute Force Cracker** - An algorithm that systematically tries to crack the password
3. **GUI Authentication App** - A protected photo gallery with login system

## Project Structure

```
cursor/
├── app_to_crack/           # Password verification program
│   ├── password_game.cpp   # Source code
│   ├── password_game       # Compiled executable
│   ├── build.sh           # Build script
│   └── output             # Output logs
├── crack_algorithm/        # Password cracking algorithm
│   ├── brute_force_cracker.cpp  # Source code
│   ├── brute_force_cracker      # Compiled executable
│   └── build.sh           # Build script
├── gui_auth_app/          # GUI authentication application
│   ├── auth_gui.py        # Python GUI application
│   └── photos/            # Photo gallery images
└── README.md              # This file
```

## Quick Start

### 1. Build and Run Password Game
```bash
cd app_to_crack
chmod +x build.sh
./build.sh
./password_game
```
**What it does:** Accepts password input and verifies if it matches the secret password "yyyyy"

### 2. Build and Run Brute Force Cracker
```bash
cd crack_algorithm
chmod +x build.sh
./build.sh
./brute_force_cracker
```
**What it does:** Systematically tries all possible 5-character combinations using characters from "daburiy" to crack the password

### 3. Run GUI Authentication App
```bash
cd gui_auth_app
python3 auth_gui.py
```
**What it does:** Provides a login interface and photo gallery after successful authentication

## How It Works

### Password Cracking Flow
1. The **Password Game** contains a hardcoded secret password: "yyyyy"
2. The **Brute Force Cracker** generates all possible 5-character combinations from the charset "daburiy"
3. Each generated password is tested against the Password Game
4. When the correct password is found, the cracker reports success with timing information

### GUI Authentication
- **Username:** admin
- **Password:** secret123
- After successful login, displays a photo gallery with navigation controls
- Features a modern dark theme UI

## Technical Details

### Password Game
- **Language:** C++
- **Secret Password:** "yyyyy" (5 y's)
- **Compilation:** Uses g++ with C++11 standard and optimization

### Brute Force Cracker
- **Language:** C++
- **Algorithm:** Systematic character combination generation
- **Charset:** "daburiy" (7 characters)
- **Password Length:** 5 characters
- **Total Combinations:** 7^5 = 16,807 passwords
- **Integration:** Automatically tests passwords against the Password Game

### GUI Authentication App
- **Language:** Python 3
- **Framework:** Tkinter
- **Image Support:** PIL/Pillow (optional, falls back to text display)
- **Features:** Login validation, photo gallery, navigation controls

## Requirements

- **C++ Compiler:** g++ with C++11 support
- **Python:** Python 3.x
- **Optional:** PIL/Pillow for image display in GUI
- **OS:** Linux/Unix (build scripts are bash-based)

## Build Scripts

Both C++ applications include build scripts that:
- Compile with optimization (-O2)
- Use C++11 standard
- Provide clear success/failure feedback
- Create executable files

## Security Note

This is a **demonstration project** for educational purposes. The password cracking techniques shown here are basic and should not be used for malicious purposes. Real-world applications use much more sophisticated security measures.

## Troubleshooting

- **Permission Denied:** Make sure build scripts are executable (`chmod +x build.sh`)
- **Compilation Errors:** Ensure g++ is installed and supports C++11
- **Python Errors:** Verify Python 3 is installed and accessible
- **Image Display Issues:** Install PIL/Pillow for better photo gallery experience

## License

This project is for educational purposes only.
