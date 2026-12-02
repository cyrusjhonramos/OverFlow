import tkinter as tk
from tkinter import ttk, messagebox

# ===================== COLORS / STYLE =====================
BG = "#0B1425"
PANEL = "#17263B"
PANEL2 = "#1C2E47"
TEXT = "#F1F5FC"
MUTED = "#A8B9D1"
BLUE = "#4F8BFF"
BLUE2 = "#6B9CFF"
GREEN = "#31D28A"
ORANGE = "#F59A61"
PURPLE = "#9B79F5"
RED = "#F27786"
BORDER = "#425978"

class PageReplacementApp:
    def __init__(self, root):
        self.root = root
        root.title("Page Replacement Simulator")
        root.configure(bg=BG)
        root.geometry("1180x780")
        root.minsize(980, 680)
        self.algorithm = None
        self.configure_styles()
        self.show_home()

    def configure_styles(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure("Treeview", background="#101E32", foreground=TEXT,
                     fieldbackground="#101E32", rowheight=30, font=("Segoe UI", 10), borderwidth=0)
        style.configure("Treeview.Heading", background="#223650", foreground=TEXT,
                     font=("Segoe UI", 10, "bold"), padding=7, relief="flat")
        style.map("Treeview", background=[("selected", "#294B76")], foreground=[("selected", TEXT)])
        style.configure("Vertical.TScrollbar", background=PANEL2, troughcolor=BG, arrowcolor=TEXT)

    def clear(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def title_bar(self, title, subtitle=None, back=False):
        bar = tk.Frame(self.root, bg=BG)
        bar.pack(fill="x", padx=28, pady=(20, 10))
        if back:
            tk.Button(bar, text="← Back", command=self.show_home, bg=PANEL2, fg=TEXT,
                      activebackground=BORDER, activeforeground=TEXT, relief="flat", padx=16, pady=7,
                      font=("Segoe UI", 10, "bold"), cursor="hand2").pack(anchor="w", pady=(0, 12))
        tk.Label(bar, text=title, bg=BG, fg=TEXT, font=("Segoe UI", 24, "bold")).pack()
        if subtitle:
            tk.Label(bar, text=subtitle, bg=BG, fg=MUTED, font=("Segoe UI", 11)).pack(pady=(5, 0))

    def show_home(self):
        self.clear()
        self.title_bar("Page Replacement Simulator", "Choose an algorithm to proceed")
        cards = tk.Frame(self.root, bg=BG)
        cards.pack(fill="both", expand=True, padx=26, pady=12)
        cards.columnconfigure((0, 1, 2), weight=1, uniform="cards")
        cards.rowconfigure(0, weight=1)
        options = [
            ("FIFO", "First-In, First-Out\nReplaces the page that has\nbeen in memory the longest.", BLUE, "▤"),
            ("OPTIMAL", "Replaces the page that\nwill not be used for the\nlongest time in the future.", GREEN, "◎"),
            ("LRU", "Least Recently Used\nReplaces the page that has\nnot been used recently.", ORANGE, "◴"),
        ]
        for i, (name, desc, accent, symbol) in enumerate(options):
            card = tk.Frame(cards, bg=PANEL, highlightbackground=accent, highlightthickness=1, bd=0)
            card.grid(row=0, column=i, padx=12, pady=18, sticky="nsew")
            tk.Label(card, text=symbol, bg=PANEL, fg=accent, font=("Segoe UI", 35, "bold")).pack(pady=(30, 10))
            tk.Label(card, text=name, bg=PANEL, fg=TEXT, font=("Segoe UI", 19, "bold")).pack(pady=4)
            tk.Label(card, text=desc, bg=PANEL, fg=MUTED, font=("Segoe UI", 11), justify="center").pack(pady=12)
            tk.Button(card, text="Select", command=lambda alg=name: self.show_input(alg), bg=accent, fg=BG,
                      activebackground=accent, activeforeground=BG, relief="flat", font=("Segoe UI", 11, "bold"),
                      padx=22, pady=9, cursor="hand2").pack(fill="x", padx=22, pady=(20, 28))
        tk.Label(self.root, text="Page Replacement Algorithm Simulator", bg=BG, fg=MUTED,
                font=("Segoe UI", 10, "italic")).pack(pady=(0, 20))

    def show_input(self, algorithm):
        self.algorithm = algorithm
        self.clear()
        self.title_bar(f"{algorithm} Algorithm", "Enter the required inputs to start the simulation.", back=True)
        body = tk.Frame(self.root, bg=PANEL, highlightbackground=BORDER, highlightthickness=1)
        body.pack(padx=60, pady=28, fill="x")
        body.columnconfigure(0, weight=5)
        body.columnconfigure(1, weight=1)

        # Independent input boxes, same layout for FIFO / Optimal / LRU
        tk.Label(body, text="Page Reference String", bg=PANEL, fg=TEXT,
                 font=("Segoe UI", 11, "bold")).grid(row=0, column=0, sticky="w", padx=(24, 10), pady=(24, 8))
        tk.Label(body, text="Number of Frames", bg=PANEL, fg=TEXT,
                 font=("Segoe UI", 11, "bold")).grid(row=0, column=1, sticky="w", padx=(10, 24), pady=(24, 8))
        self.pages_entry = tk.Entry(body, bg="#0E1A2C", fg=TEXT, insertbackground=TEXT,
                                   relief="flat", font=("Segoe UI", 13), highlightbackground=BORDER,
                                   highlightthickness=1)
        self.pages_entry.grid(row=1, column=0, sticky="ew", padx=(24, 10), ipady=11)
        self.pages_entry.insert(0, "")
        self.frames_entry = tk.Entry(body, bg="#0E1A2C", fg=TEXT, insertbackground=TEXT,
                                    relief="flat", font=("Segoe UI", 13), highlightbackground=BORDER,
                                    highlightthickness=1)
        self.frames_entry.grid(row=1, column=1, sticky="ew", padx=(10, 24), ipady=11)
        tk.Label(body, text="Example: 7 0 1 2 0 3 0 4", bg=PANEL, fg=MUTED,
                 font=("Segoe UI", 9)).grid(row=2, column=0, sticky="w", padx=24, pady=(7, 0))
        tk.Label(body, text="", bg=PANEL, fg=MUTED,
                 font=("Segoe UI", 9)).grid(row=2, column=1, sticky="w", padx=10, pady=(7, 0))
        actions = tk.Frame(body, bg=PANEL)
        actions.grid(row=3, column=0, columnspan=2, pady=26)
        tk.Button(actions, text="▶  Run Simulation", command=self.run_simulation,
                 bg=BLUE, fg="white", activebackground=BLUE2, activeforeground="white",
                 relief="flat", font=("Segoe UI", 11, "bold"), padx=30, pady=11,
                 cursor="hand2").pack()
        self.pages_entry.focus_set()

    #data
    def parse_inputs(self):
        raw_pages = self.pages_entry.get().replace(",", " ").split()
        if not raw_pages:
            raise ValueError("Please enter a page reference string.")
        if any(not p.isdigit() for p in raw_pages):
            raise ValueError("Page references must be whole numbers (0, 1, 2, ...).")
        raw_frames = self.frames_entry.get().strip()
        if not raw_frames or not raw_frames.isdigit() or int(raw_frames) < 1:
            raise ValueError("Please enter a valid number of frames (minimum 1).")
        return [int(p) for p in raw_pages], int(raw_frames)


    @staticmethod
    def simulate_fifo(pages, frame_count):
        memory = [None] * frame_count
        pointer = 0
        steps, faults = [], 0
        for page in pages:
            replaced_page = "-"
            if page in memory:
                hit, index = True, memory.index(page)
            else:
                hit, index = False, pointer
                replaced_page = memory[index] if memory[index] is not None else "-"
                memory[index] = page
                pointer = (pointer + 1) % frame_count
                faults += 1
            steps.append({"page": page, "frames": memory.copy(), "hit": hit,
                         "replaced": replaced_page, "index": index})
        return steps, faults


    @staticmethod
    def simulate_optimal(pages, frame_count):
        # Keep a fixed-size frame list so empty slots always display as "-"
        # and the Result column stays aligned for every algorithm.


        memory = [None] * frame_count #COLUMN
        steps, faults = [], 0 #STORES THE RESULT FOR EVERY PAGE REFERENCE


        #Checks weather it already exists in memory
        for i, page in enumerate(pages):
            replaced_page = "-"

            if page in memory:
                hit = True
                index = memory.index(page)
            else:
                #Finds the position
                hit = False
                faults += 1

                #Checking, empty frame
                if None in memory:
                    index = memory.index(None)

                else:
                    # All page fault occurs || all memory frames are occupied
                    future = pages[i + 1:]
                    distances = [
                        future.index(p) if p in future else float("inf")
                        for p in memory
                    ]
                    index = distances.index(max(distances))
                    replaced_page = memory[index]
                memory[index] = page
            steps.append({"page": page, "frames": memory.copy(), "hit": hit,
                          "replaced": replaced_page, "index": index})
        return steps, faults


    @staticmethod
    def simulate_lru(pages, frame_count):
        # Fixed-size slots prevent FAULT/HIT labels from shifting into F1-Fn.
        memory = [None] * frame_count
        recently_used = []
        steps, faults = [], 0
        for page in pages:
            replaced_page = "-"
            if page in memory:
                hit = True
                index = memory.index(page)
                recently_used.remove(page)
                recently_used.append(page)
            else:
                hit = False
                faults += 1
                if None in memory:
                    index = memory.index(None)
                else:
                    victim = recently_used.pop(0)
                    index = memory.index(victim)
                    replaced_page = victim
                memory[index] = page
                recently_used.append(page)
            steps.append({"page": page, "frames": memory.copy(), "hit": hit,
                          "replaced": replaced_page, "index": index})
        return steps, faults


    def run_simulation(self):
        try:
            pages, frame_count = self.parse_inputs()
        except ValueError as exc:
            messagebox.showerror("Invalid Input", str(exc))
            return
        if self.algorithm == "FIFO":
            steps, faults = self.simulate_fifo(pages, frame_count)
        elif self.algorithm == "OPTIMAL":
            steps, faults = self.simulate_optimal(pages, frame_count)
        else:
            steps, faults = self.simulate_lru(pages, frame_count)
        self.show_results(pages, frame_count, steps, faults)

    def metric_card(self, parent, title, value, accent):
        card = tk.Frame(parent, bg=PANEL, highlightbackground=accent, highlightthickness=1)
        card.pack(side="left", fill="x", expand=True, padx=5)
        tk.Label(card, text=title, bg=PANEL, fg=MUTED, font=("Segoe UI", 9, "bold")).pack(pady=(10, 3))
        tk.Label(card, text=value, bg=PANEL, fg=accent, font=("Segoe UI", 17, "bold")).pack(pady=(0, 10))

    def show_results(self, pages, frame_count, steps, faults):
        self.clear()
        self.title_bar(f"{self.algorithm} Algorithm — Simulation Result")
        total = len(pages)
        hits = total - faults

        # Fault Ratio = Page Faults / Total References
        # Hit Ratio   = Page Hits / Total References
        fault_ratio = faults / total
        hit_ratio = hits / total

        # Display the user's original inputs at the top of the results page.
        input_panel = tk.Frame(self.root, bg=PANEL, highlightbackground=BORDER, highlightthickness=1)
        input_panel.pack(fill="x", padx=22, pady=(0, 12))

        tk.Label(input_panel, text="Simulation Inputs", bg=PANEL, fg=TEXT,
                 font=("Segoe UI", 12, "bold")).grid(row=0, column=0, columnspan=2,
                                                     sticky="w", padx=16, pady=(10, 6))

        tk.Label(input_panel, text="Page Reference String", bg=PANEL, fg=MUTED,
                 font=("Segoe UI", 9, "bold")).grid(row=1, column=0, sticky="w",
                                                    padx=16, pady=(2, 3))
        tk.Label(input_panel, text=" ".join(str(page) for page in pages), bg=PANEL, fg=TEXT,
                 font=("Segoe UI", 10), justify="left", anchor="w", wraplength=850).grid(
                     row=2, column=0, sticky="w", padx=16, pady=(0, 10))

        tk.Label(input_panel, text="Number of Frames", bg=PANEL, fg=MUTED,
                 font=("Segoe UI", 9, "bold")).grid(row=1, column=1, sticky="w",
                                                    padx=24, pady=(2, 3))
        tk.Label(input_panel, text=str(frame_count), bg=PANEL, fg=TEXT,
                 font=("Segoe UI", 12, "bold")).grid(row=2, column=1, sticky="w",
                                                     padx=24, pady=(0, 10))
        input_panel.columnconfigure(0, weight=5)
        input_panel.columnconfigure(1, weight=1)

        metrics = tk.Frame(self.root, bg=BG)
        metrics.pack(fill="x", padx=14, pady=(5, 12))
        self.metric_card(metrics, "Total References", str(total), BLUE2)
        self.metric_card(metrics, "Page Faults", str(faults), RED)
        self.metric_card(metrics, "Page Hits", str(hits), GREEN)
        # Ratios shown in two decimal places for FIFO, Optimal, and LRU
        self.metric_card(metrics, "Fault Ratio", f"{fault_ratio:.2f}", ORANGE)
        self.metric_card(metrics, "Hit Ratio", f"{hit_ratio:.2f}", PURPLE)

        tk.Label(self.root, text="Step-by-Step Table", bg=BG, fg=TEXT,
                 font=("Segoe UI", 14, "bold")).pack(anchor="w", padx=22, pady=(5, 7))
        table_wrap = tk.Frame(self.root, bg=BG)
        table_wrap.pack(fill="both", expand=True, padx=18, pady=(0, 10))
        columns = ["Step", "Page"] + [f"F{i+1}" for i in range(frame_count)] + ["Result", "Replaced"]
        tree = ttk.Treeview(table_wrap, columns=columns, show="headings")
        vsb = ttk.Scrollbar(table_wrap, orient="vertical", command=tree.yview)
        hsb = ttk.Scrollbar(table_wrap, orient="horizontal", command=tree.xview)
        tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)
        tree.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")
        hsb.grid(row=1, column=0, sticky="ew")
        table_wrap.rowconfigure(0, weight=1)
        table_wrap.columnconfigure(0, weight=1)
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=82, minwidth=62, anchor="center", stretch=True)
        tree.column("Step", width=60, minwidth=50)
        tree.column("Page", width=70, minwidth=60)
        tree.column("Result", width=95, minwidth=75)
        tree.column("Replaced", width=95, minwidth=75)
        tree.tag_configure("hit", background="#174B3A", foreground="#DFFFEF")
        tree.tag_configure("fault", background="#512C3B", foreground="#FFE8EE")
        tree.tag_configure("empty", background="#101E32", foreground=MUTED)
        for idx, step in enumerate(steps, 1):
            row = [idx, step["page"]] + ["-" if val is None else val for val in step["frames"]]
            row += ["HIT" if step["hit"] else "FAULT", step["replaced"]]
            tree.insert("", "end", values=row, tags=("hit" if step["hit"] else "fault",))

        footer = tk.Frame(self.root, bg=BG)
        footer.pack(fill="x", padx=20, pady=(5, 20))
        tk.Button(footer, text="↻  Do Another Computation", command=self.show_home,
                 bg=PURPLE, fg="white", activebackground=PURPLE, activeforeground="white",
                 relief="flat", font=("Segoe UI", 11, "bold"), padx=22, pady=10,
                 cursor="hand2").pack(side="left", padx=(25, 12))
        tk.Button(footer, text="⏻  Exit", command=self.root.destroy,
                 bg="#637D9E", fg="white", activebackground="#637D9E", activeforeground="white",
                 relief="flat", font=("Segoe UI", 11, "bold"), padx=32, pady=10,
                 cursor="hand2").pack(side="right", padx=(12, 25))

if __name__ == "__main__":
    root = tk.Tk()
    app = PageReplacementApp(root)
    root.mainloop()
