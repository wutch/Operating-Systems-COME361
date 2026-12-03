import tkinter as tk
from tkinter import ttk
from tkinter.scrolledtext import ScrolledText

from main import ALGORITHMS, generate_report


def start_gui():
    window = tk.Tk()
    window.title("Memory Management Simulator")
    navy = "#182E48"
    teal = "#087F78"
    window.configure(bg="#EAF1F5")
    window.option_add("*Font", ("Segoe UI", 10))
    style = ttk.Style(window)
    style.theme_use("clam")
    style.configure("TFrame", background="white")
    style.configure("TLabel", background="white", foreground=navy)
    style.configure("TEntry", padding=5)
    style.configure("TCombobox", padding=5)
    style.configure("Run.TButton", background=teal, foreground="white",
                    padding=(16, 7), font=("Segoe UI", 10, "bold"))
    style.map("Run.TButton", background=[("pressed", "#065752"), ("active", "#096D67")])

    tk.Label(window, text="Memory allocation", bg=navy, fg="white",
             font=("Segoe UI", 20, "bold"), anchor="w", padx=22, pady=14).pack(fill="x")
    frame = ttk.Frame(window, padding=16)
    frame.pack(fill="both", expand=True, padx=14, pady=14)
    frame.columnconfigure(1, weight=1)
    frame.rowconfigure(6, weight=1)

    ttk.Label(frame, text="Simulation inputs", font=("Segoe UI", 12, "bold")).grid(
        row=0, column=0, columnspan=2, sticky="w"
    )
    ttk.Label(frame, text="Enter sizes in MB, separated by commas.").grid(
        row=1, column=0, columnspan=2, sticky="w", pady=(2, 12)
    )
    ttk.Label(frame, text="Memory blocks").grid(row=2, column=0, sticky="w", padx=(0, 12))
    blocks = ttk.Entry(frame)
    blocks.grid(row=2, column=1, sticky="ew", pady=3)
    blocks.insert(0, "100, 500, 200, 300")

    ttk.Label(frame, text="Process sizes").grid(row=3, column=0, sticky="w")
    processes = ttk.Entry(frame)
    processes.grid(row=3, column=1, sticky="ew", pady=3)
    processes.insert(0, "180, 250, 100")

    choices = {name: key for key, (name, _) in ALGORITHMS.items()}
    choices["Compare all algorithms"] = "4"
    ttk.Label(frame, text="Algorithm").grid(row=4, column=0, sticky="w")
    algorithm = ttk.Combobox(frame, values=list(choices), state="readonly")
    algorithm.grid(row=4, column=1, sticky="ew", pady=3)
    algorithm.set("Compare all algorithms")

    ttk.Label(frame, text="Results", font=("Segoe UI", 12, "bold")).grid(
        row=5, column=0, sticky="sw", pady=8
    )
    output = ScrolledText(frame, width=76, height=20, font=("Consolas", 10),
                          bg=navy, fg="#EDF5FA", padx=14, pady=10, relief="flat", wrap="word")
    output.grid(row=6, column=0, columnspan=2, sticky="nsew")
    output.tag_configure("heading", foreground="#71E1D0", font=("Consolas", 11, "bold"))
    output.tag_configure("error", foreground="#FFC29D")

    def run():
        try:
            block_sizes = [int(value) for value in blocks.get().split(",")]
            process_sizes = [int(value) for value in processes.get().split(",")]
            result = generate_report(block_sizes, process_sizes, choices[algorithm.get()])
        except ValueError:
            result = "Enter positive whole numbers in both fields. Example: 100, 500, 200."

        output.configure(state="normal")
        output.delete("1.0", "end")
        for line in result.splitlines(keepends=True):
            title = line.strip()
            if title in choices or title == "MEMORY MANAGEMENT SIMULATOR":
                output.insert("end", line, "heading")
            elif title.startswith("Enter positive"):
                output.insert("end", line, "error")
            else:
                output.insert("end", line)
        output.yview_moveto(0)
        output.configure(state="disabled")

    ttk.Button(frame, text="Run simulation", style="Run.TButton", command=run).grid(
        row=5, column=1, sticky="e", pady=8
    )
    run()
    window.mainloop()


if __name__ == "__main__":
    start_gui()
