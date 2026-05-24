# Development Guide

## Development Environment

This project was developed using:
- Python 3.12 from `/opt/anaconda3/envs/python312/`
- macOS with tkinter 8.6

## Setup

The script is a single standalone file with no external dependencies beyond the Python standard library.

### Testing Locally

```bash
python darklib_generator.py
```

### Building Windows Executable

The project uses GitHub Actions to automatically build Windows executables on push.

To build manually on Windows:

```bash
pip install pyinstaller
python build_windows.py
```

Or directly:

```bash
pyinstaller --onefile --windowed --name DarkLibGenerator darklib_generator.py
```

The executable will be in `dist/DarkLibGenerator.exe`.

## Project Structure

```
darklib/
├── darklib_generator.py      # Main application (all code in one file)
├── darks.scs                  # Example template
├── README.md                  # User documentation
├── DEVELOPMENT.md             # This file
├── BUILD_WINDOWS.md           # Windows build instructions
├── .github/workflows/         # GitHub Actions
│   └── build-windows.yml      # Auto-build Windows .exe
└── build_windows.py           # Build helper script
```

## Script Structure

The application is intentionally kept as a single file for simplicity:

1. **parse_lines()** - Parse numeric input from text
2. **generate_script()** - Generate .scs script content
3. **on_generate()** - Button click handler
4. **GUI setup** - tkinter interface creation

## Contributing

1. Make changes to `darklib_generator.py`
2. Test locally on your platform
3. Push to main - GitHub Actions will build Windows .exe automatically
4. Download .exe from Actions artifacts to verify Windows build

## Release Process

To create a release with attached .exe:

```bash
git tag v1.0.0
git push origin v1.0.0
```

GitHub Actions will automatically:
1. Build the Windows executable
2. Create a GitHub Release
3. Attach the .exe to the release
