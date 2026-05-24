# SharpCap Dark Library Generator

A simple Python GUI for generating SharpCap dark library sequence scripts (.scs files).

## Requirements

- Python 3.12 (available in `/opt/anaconda3/envs/python312/`)
- tkinter (included with Python)

## Usage

Run the script:

```bash
./darklib_generator.py
```

Or:

```bash
/opt/anaconda3/envs/python312/bin/python3.12 darklib_generator.py
```

### Input Format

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

### Output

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

## Files

- `darklib_generator.py` - Main application (standalone, single file)
- `darks.scs` - Example template file
- `README.md` - This file
