"""GUI for SharpCap dark library script generator."""

import tkinter as tk
from tkinter import filedialog, messagebox

from darklibgen.constants import TEMP_MIN, TEMP_MAX, TEMP_DEFAULT
from darklibgen.validators import parse_numeric_lines
from darklibgen.generator import generate_sequence


class DarkLibGeneratorApp:
    """GUI application for generating SharpCap dark library scripts."""

    def __init__(self, root: tk.Tk) -> None:
        """Initialize the application.

        Args:
            root: The tkinter root window.
        """
        self.root = root
        self.root.title("SharpCap Dark Library Generator")
        self.root.geometry("600x500")

        self._create_widgets()

    def _create_widgets(self) -> None:
        """Create and layout all GUI widgets."""
        main_frame = tk.Frame(self.root, padx=10, pady=10)
        main_frame.pack(fill=tk.BOTH, expand=True)

        tk.Label(main_frame, text="Exposure Times (seconds, one per line):").pack(anchor=tk.W)
        self.times_text = tk.Text(main_frame, height=6, width=50)
        self.times_text.pack(fill=tk.BOTH, expand=True, pady=(0, 10))

        tk.Label(main_frame, text="Gain Values (one per line):").pack(anchor=tk.W)
        self.gains_text = tk.Text(main_frame, height=6, width=50)
        self.gains_text.pack(fill=tk.BOTH, expand=True, pady=(0, 10))

        temp_frame = tk.Frame(main_frame)
        temp_frame.pack(fill=tk.X, pady=10)

        tk.Label(temp_frame, text="Temperature (°C):").pack(side=tk.LEFT)
        self.temp_label = tk.Label(temp_frame, text=str(TEMP_DEFAULT), width=5)
        self.temp_label.pack(side=tk.LEFT, padx=10)

        self.temp_scale = tk.Scale(
            temp_frame,
            from_=TEMP_MIN,
            to=TEMP_MAX,
            orient=tk.HORIZONTAL,
            command=self._on_temp_change
        )
        self.temp_scale.set(TEMP_DEFAULT)
        self.temp_scale.pack(side=tk.LEFT, fill=tk.X, expand=True)

        button_frame = tk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=10)

        tk.Button(
            button_frame,
            text="Generate .scs File",
            command=self._on_generate,
            font=("Arial", 14, "bold"),
            padx=30,
            pady=15,
            relief=tk.RAISED,
            borderwidth=3
        ).pack(side=tk.LEFT, padx=5)

    def _on_temp_change(self, value: str) -> None:
        """Update temperature label when scale changes.

        Args:
            value: New temperature value from scale.
        """
        self.temp_label.config(text=value)

    def _on_generate(self) -> None:
        """Handle generate button click."""
        try:
            times = parse_numeric_lines(self.times_text.get("1.0", tk.END))
            gains = parse_numeric_lines(self.gains_text.get("1.0", tk.END))
            temperature = self.temp_scale.get()

            script = generate_sequence(times, gains, temperature)

            file_path = filedialog.asksaveasfilename(
                defaultextension=".scs",
                filetypes=[("SharpCap Script", "*.scs"), ("All Files", "*.*")],
                initialfile="dark_library.scs"
            )

            if file_path:
                with open(file_path, 'w') as f:
                    f.write(script)
                messagebox.showinfo("Success", f"Script saved to:\n{file_path}")

        except ValueError as e:
            messagebox.showerror("Input Error", str(e))
