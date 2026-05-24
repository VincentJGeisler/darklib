"""Entry point for SharpCap dark library generator."""

import tkinter as tk

from darklibgen.app import DarkLibGeneratorApp


def main() -> None:
    """Run the application."""
    root = tk.Tk()
    app = DarkLibGeneratorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
