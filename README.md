# SharpCap Dark Library Generator

A Python GUI application for generating SharpCap dark library sequence scripts (.scs files).

## Features

- Simple tkinter-based GUI
- Configure exposure times, gain values, and temperature
- Automatically generates properly formatted .scs files
- Iterates by gain first, then exposure time (optimizes for minimal gain changes)

## Requirements

- Python 3.12 (available in `/opt/anaconda3/envs/python312/`)
- tkinter (included with Python)

## Usage

### Running the Application

```bash
./run.py
```

Or:

```bash
/opt/anaconda3/envs/python312/bin/python3.12 -m darklibgen
```

### Input Format

1. **Exposure Times**: Enter one exposure time per line (in seconds)
   ```
   1
   2
   5
   10
   15
   20
   ```

2. **Gain Values**: Enter one gain value per line
   ```
   120
   200
   300
   ```

3. **Temperature**: Use the slider to select temperature from 0 to -20°C (default: -14°C)

### Output

Click "Generate .scs File" to create a SharpCap sequence file. The generated script will:

- Cool down to the specified temperature before each capture
- Iterate through all exposure times for each gain value
- Create master dark frames from 10 frames per configuration

### Example Output

For times [1, 2, 5] and gains [120, 200] at -14°C:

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

## Project Structure

```
darklibgenerator/
├── darklibgen/           # Main package
│   ├── __init__.py       # Package marker
│   ├── __main__.py       # Entry point
│   ├── app.py            # GUI implementation
│   ├── constants.py      # Configuration constants
│   ├── generator.py      # Script generation logic
│   └── validators.py     # Input validation
├── run.py                # Convenience launcher
├── darks.scs             # Example template file
└── README.md             # This file
```

## Development

The code is organized into separate concerns:

- **constants.py**: Configuration values (defaults, limits)
- **validators.py**: Input parsing and validation (pure functions)
- **generator.py**: Script generation (pure functions, no GUI dependencies)
- **app.py**: tkinter GUI and event handling
- **__main__.py**: Application entry point
