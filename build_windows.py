#!/opt/anaconda3/envs/python312/bin/python3.12
"""Build script for creating Windows executable."""

import subprocess
import sys

def main():
    print("Building Windows executable with PyInstaller...")

    cmd = [
        "pyinstaller",
        "--onefile",
        "--windowed",
        "--name", "DarkLibGenerator",
        "--icon", "NONE",
        "--add-data", "darks.scs:.",
        "darklib_generator.py"
    ]

    try:
        subprocess.run(cmd, check=True)
        print("\nBuild complete! Executable is in dist/DarkLibGenerator.exe")
    except subprocess.CalledProcessError as e:
        print(f"Build failed: {e}")
        sys.exit(1)
    except FileNotFoundError:
        print("PyInstaller not found. Install it with:")
        print("  pip install pyinstaller")
        sys.exit(1)

if __name__ == "__main__":
    main()
