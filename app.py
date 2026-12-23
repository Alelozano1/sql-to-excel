"""Desktop app: paste IDs, click Export, and the spreadsheet opens on your Desktop."""

import os
import subprocess
import sys
import tkinter as tk
from tkinter import messagebox, ttk

from exporter import QUERIES, export, parse_ids


def open_file(path):
    if sys.platform.startswith("win"):
        os.startfile(path)  # type: ignore[attr-defined]
    elif sys.platform == "darwin":
        subprocess.run(["open", path], check=False)
    else:
        subprocess.run(["xdg-open", path], check=False)


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("SQL to Excel")
        self.resizable(False, False)

        frame = ttk.Frame(self, padding=12)
        frame.grid()

        ttk.Label(frame, text="Search by:").grid(row=0, column=0, sticky="w")
        self.mode = ttk.Combobox(frame, values=list(QUERIES), state="readonly", width=20)
        self.mode.current(0)
        self.mode.grid(row=0, column=1, sticky="w", pady=(0, 8))

        ttk.Label(frame, text="Paste one ID per line:").grid(row=1, column=0, columnspan=2, sticky="w")
        self.ids = tk.Text(frame, width=40, height=10)
        self.ids.grid(row=2, column=0, columnspan=2, pady=(4, 8))

        ttk.Button(frame, text="Export to Excel", command=self.run).grid(row=3, column=0, columnspan=2)

    def run(self):
        ids = parse_ids(self.ids.get("1.0", "end"))
        try:
            path = export(ids, self.mode.get())
        except Exception as exc:  # show any error to the user instead of crashing
            messagebox.showerror("Export failed", str(exc))
            return
        open_file(str(path))
        messagebox.showinfo("Done", f"Saved {path.name} to {path.parent}")


if __name__ == "__main__":
    App().mainloop()
