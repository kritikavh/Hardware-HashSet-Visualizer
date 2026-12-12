
import tkinter as tk
import matplotlib
matplotlib.use("TkAgg")  # Forces a separate interface rendering window
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# -----------------------------------------------------------------
# 1. CORE ENGINE
# -----------------------------------------------------------------
class HardwareHashSetEngine:
    def __init__(self, total_slots=8):
        self.total_slots = total_slots
        self.hardware_array = {i: [] for i in range(8)}

    def get_index(self, item):
        ascii_sum = sum(ord(char) for char in item)
        hash_code = ascii_sum * 31
        return hash_code % self.total_slots, ascii_sum, hash_code

    def add(self, item):
        idx, ascii_sum, scrambled = self.get_index(item)
        if item in self.hardware_array[idx]:
            return f"🛑 REJECTED: Duplicate found inside Slot [{idx}]."
        self.hardware_array[idx].append(item)
        return f"✅ SUCCESS: Allocated '{item}' cleanly into Slot [{idx}]."

# -----------------------------------------------------------------
# 2. APPLICATION WINDOW CANVAS LAYOUT
# -----------------------------------------------------------------
class GraphApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Hardware Level RAM HashSet Mapping Visualization")
        self.root.geometry("900x600")
        self.root.configure(bg="#0f141c")
        
        self.engine = HardwareHashSetEngine()
        self.build_ui()
        self.render_graph()

    def build_ui(self):
        # Interactive entry bar layout system 
        control_panel = tk.Frame(self.root, bg="#161b22", bd=1, relief=tk.SOLID)
        control_panel.pack(fill=tk.X, padx=15, pady=15)
        
        tk.Label(control_panel, text="Data Entry:", font=("Arial", 11, "bold"), fg="#c9d1d9", bg="#161b22").pack(side=tk.LEFT, padx=15, pady=12)
        
        self.entry_box = tk.Entry(control_panel, font=("Arial", 12), width=15, bg="#0d1117", fg="#c9d1d9", insertbackground="white")
        self.entry_box.pack(side=tk.LEFT, padx=5, pady=12)
        
        tk.Button(control_panel, text="Write to RAM (Add)", command=self.action_add, font=("Arial", 9, "bold"), bg="#238636", fg="white", relief=tk.FLAT).pack(side=tk.LEFT, padx=6)

        # Instruction logs output workspace terminal box channel
        self.terminal = tk.Label(self.root, text=">>> System initialized. Ready for operations.", font=("Courier", 11), bg="#161b22", fg="#7ee787", anchor="w", justify="left", padx=10, pady=10)
        self.terminal.pack(fill=tk.X, padx=15, pady=5)

        # Core Graph Canvas Framework Plotter allocation
        self.fig, self.ax = plt.subplots(figsize=(8, 3.5), facecolor="#0f141c")
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.root)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=15, pady=10)

    def action_add(self):
        val = self.entry_box.get().strip()
        if not val: return
        msg = self.engine.add(val)
        idx, ascii_sum, scrambled = self.engine.get_index(val)
        
        log_stream = f"⚡ CPU Register: '{val}' -> ASCII Sum: {ascii_sum} -> Modulo Index: Slot [{idx}]\n{msg}"
        self.terminal.config(text=log_stream)
        self.render_graph()
        self.entry_box.delete(0, tk.END)

    def render_graph(self):
        self.ax.clear()
        self.ax.set_facecolor("#0d1117")
        
        slots = list(self.engine.hardware_array.keys())
        counts = [len(self.engine.hardware_array[i]) for i in slots]
        
        colors = ["#2ea043" if c > 0 else "#21262d" for c in counts]
        bars = self.ax.bar(slots, counts, color=colors, edgecolor="#58a6ff", linewidth=1)
        
        # Display data inside the cells 
        for idx, bar in enumerate(bars):
            items = self.engine.hardware_array[idx]
            if items:
                display_text = ", ".join(items)
                self.ax.text(bar.get_x() + bar.get_width()/2, 0.2, display_text, ha='center', va='bottom', color='#ffffff', fontsize=9, fontweight='bold')

        self.ax.set_title("HARDWARE MEMORY TOPOLOGY MATRIX MAP (RAM BLOCK GRAPHS)", color="#c9d1d9", fontsize=11, fontweight="bold")
        self.ax.set_xlim(-0.5, 7.5)
        self.ax.set_ylim(0, 4)
        self.ax.set_xticks(range(8))
        self.ax.set_xticklabels([f"Slot {i}" for i in range(8)], color="#8b949e")
        self.ax.get_yaxis().set_visible(False)
        for spine in self.ax.spines.values(): spine.set_visible(False)
        
        self.fig.tight_layout()
        self.canvas.draw()

# --- MANDATORY ROOT EXECUTION ENTRY POINT BLOCK ---
# This MUST sit at the absolute left margin (zero spaces behind it)
if __name__ == "__main__":
    root = tk.Tk()
    app = GraphApp(root)
    root.mainloop()
