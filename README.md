# SharpCap Dark Library Generator

A simple GUI application for generating SharpCap dark library sequence scripts (.scs files).

## Download

### Windows Users (Recommended)

Download the latest `DarkLibGenerator.exe` from the [Releases](https://github.com/VincentJGeisler/darklib/releases) page or [Actions](https://github.com/VincentJGeisler/darklib/actions) artifacts.

**No installation required** - just run the .exe file.

### Running from Source (All Platforms)

If you prefer to run from source or are on macOS/Linux:

**Requirements:**
- Python 3.8 or newer
- tkinter (usually included with Python)

**Run:**
```bash
python darklib_generator.py
```

Or make it executable:
```bash
chmod +x darklib_generator.py
./darklib_generator.py
```

**Note for Linux users:** If tkinter is not installed:
```bash
# Ubuntu/Debian
sudo apt-get install python3-tk

# Fedora
sudo dnf install python3-tkinter

# Arch
sudo pacman -S tk
```

## Usage

1. **Exposure Times**: Enter one exposure time per line (in seconds)
   ```
   1
   2
   5
   10
   ```

2. **Gain Values**: Enter one gain value per line
   ```
   120
   200
   300
   ```

3. **Temperature**: Use the slider to select temperature from -20 to 0°C (default: -14°C)

4. Click **Generate .scs File** to save the script

## Output Format

The generated script iterates through all exposure times for each gain value:

```
SEQUENCE
    COOL DOWN TO -14 RATE 8 TOLERANCE 1
    SET EXPOSURE TO 1
    SET GAIN TO 120
    CREATE MASTER DARK FROM 10 FRAMES
    COOL DOWN TO -14 RATE 8 TOLERANCE 1
    SET EXPOSURE TO 2
    SET GAIN TO 120
    CREATE MASTER DARK FROM 10 FRAMES
    ...
END SEQUENCE
```

This ordering minimizes gain changes during capture, keeping the camera at one gain setting while cycling through all exposure times.

## Files

- `darklib_generator.py` - Main application (standalone, single file)
- `darks.scs` - Example template file

## License

Copyright © 2026 Vince Geisler. All rights reserved.
