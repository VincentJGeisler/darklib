# Building Windows Executable

## Option 1: Build on Windows Machine

On a Windows machine with Python 3.12 installed:

1. Install PyInstaller:
   ```cmd
   pip install pyinstaller
   ```

2. Run the build script:
   ```cmd
   python build_windows.py
   ```

   Or manually:
   ```cmd
   pyinstaller --onefile --windowed --name DarkLibGenerator darklib_generator.py
   ```

3. The executable will be in `dist/DarkLibGenerator.exe`

## Option 2: Manual PyInstaller Command

```cmd
pyinstaller --onefile --windowed --name DarkLibGenerator darklib_generator.py
```

Options explained:
- `--onefile`: Creates a single .exe file
- `--windowed`: No console window (GUI only)
- `--name`: Name of the executable

## Option 3: GitHub Actions (Automated)

I can set up a GitHub Actions workflow that automatically builds the Windows executable whenever you push to the repository. The .exe will be available as a downloadable artifact.

Would you like me to set that up?

## Distribution

Once built, you can distribute just the `DarkLibGenerator.exe` file. Users don't need Python installed - it's fully standalone.

## File Size

The executable will be around 15-25 MB because it includes the Python interpreter and all necessary libraries.
