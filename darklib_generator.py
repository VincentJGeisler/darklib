#!/opt/anaconda3/envs/python312/bin/python3.12
"""Simple SharpCap dark library script generator."""

import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext


def parse_lines(text):
    """Parse numeric values from text, one per line."""
    values = []
    for line in text.strip().split('\n'):
        line = line.strip()
        if line:
            try:
                values.append(int(line))
            except ValueError:
                raise ValueError(f"Invalid number: {line}")
    if not values:
        raise ValueError("Please enter at least one value")
    return values


def generate_script(times, gains, temperature):
    """Generate the .scs script."""
    lines = ["SEQUENCE"]
    for gain in gains:
        for time in times:
            lines.append(f"    COOL DOWN TO {temperature} RATE 8 TOLERANCE 1")
            lines.append(f"    SET EXPOSURE TO {time}")
            lines.append(f"    SET GAIN TO {gain}")
            lines.append(f"    CREATE MASTER DARK FROM 10 FRAMES")
    lines.append("END SEQUENCE")
    return '\n'.join(lines)


def on_generate():
    """Handle generate button click."""
    try:
        times_text = times_box.get("1.0", tk.END)
        gains_text = gains_box.get("1.0", tk.END)

        times = parse_lines(times_text)
        gains = parse_lines(gains_text)
        temperature = temp_var.get()

        script = generate_script(times, gains, temperature)

        filename = filedialog.asksaveasfilename(
            defaultextension=".scs",
            filetypes=[("SharpCap Script", "*.scs"), ("All Files", "*.*")],
            initialfile="dark_library.scs"
        )

        if filename:
            with open(filename, 'w') as f:
                f.write(script)
            messagebox.showinfo("Success", f"Saved to:\n{filename}")

    except ValueError as e:
        messagebox.showerror("Input Error", str(e))
    except Exception as e:
        messagebox.showerror("Error", str(e))


# Create main window
root = tk.Tk()
root.title("SharpCap Dark Library Generator")
root.geometry("500x600")

# Times section
tk.Label(root, text="Exposure Times (seconds, one per line):", font=("Arial", 11)).pack(pady=(10,5))
times_box = scrolledtext.ScrolledText(root, height=8, width=50, font=("Arial", 11))
times_box.pack(padx=10)

# Gains section
tk.Label(root, text="Gain Values (one per line):", font=("Arial", 11)).pack(pady=(10,5))
gains_box = scrolledtext.ScrolledText(root, height=8, width=50, font=("Arial", 11))
gains_box.pack(padx=10)

# Temperature section
temp_frame = tk.Frame(root)
temp_frame.pack(pady=15)
tk.Label(temp_frame, text="Temperature (°C):", font=("Arial", 11)).pack(side=tk.LEFT, padx=5)
temp_var = tk.IntVar(value=-14)
temp_label = tk.Label(temp_frame, text="-14", font=("Arial", 11, "bold"), width=5)
temp_label.pack(side=tk.LEFT, padx=5)
def update_temp(val):
    temp_label.config(text=str(int(float(val))))
temp_slider = tk.Scale(temp_frame, from_=-20, to=0, orient=tk.HORIZONTAL,
                       variable=temp_var, command=update_temp, length=200)
temp_slider.pack(side=tk.LEFT, padx=5)

# Generate button
generate_btn = tk.Button(root, text="Generate .scs File", command=on_generate,
                        font=("Arial", 16, "bold"), padx=40, pady=20)
generate_btn.pack(pady=20)

root.mainloop()
