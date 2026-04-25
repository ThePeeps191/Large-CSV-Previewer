import tkinter as tk
from tkinter import filedialog, ttk, messagebox
import pandas as pd

class CSVPreviewer:
    def __init__(self, root):
        self.root = root
        self.root.title("Large CSV Previewer")
        self.root.geometry("1000x600")

        # Top Frame for controls
        controls = tk.Frame(root, pady=10)
        controls.pack(side=tk.TOP, fill=tk.X)

        self.btn_open = tk.Button(controls, text="Select CSV File", command=self.load_csv)
        self.btn_open.pack(side=tk.LEFT, padx=10)

        self.lbl_status = tk.Label(controls, text="No file selected", fg="gray")
        self.lbl_status.pack(side=tk.LEFT, padx=10)

        # Table Frame
        self.table_frame = tk.Frame(root)
        self.table_frame.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)

        # Treeview (Table)
        self.tree = ttk.Treeview(self.table_frame)
        
        # Scrollbars
        self.vsb = ttk.Scrollbar(self.table_frame, orient="vertical", command=self.tree.yview)
        self.hsb = ttk.Scrollbar(self.table_frame, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=self.vsb.set, xscrollcommand=self.hsb.set)

        self.vsb.pack(side=tk.RIGHT, fill=tk.Y)
        self.hsb.pack(side=tk.BOTTOM, fill=tk.X)
        self.tree.pack(expand=True, fill=tk.BOTH)

    def load_csv(self):
        file_path = filedialog.askopenfilename(filetypes=[("CSV files", "*.csv")])
        
        if file_path:
            try:
                # Only read first 100 lines
                df = pd.read_csv(file_path, nrows=100)
                
                self.display_data(df)
                self.lbl_status.config(text=f"Previewing first 100 rows of: {file_path.split('/')[-1]}", fg="black")
            except Exception as e:
                messagebox.showerror("Error", f"Could not read file: {e}")

    def display_data(self, df):
        # Clear existing data
        self.tree.delete(*self.tree.get_children())
        
        # Set up columns
        self.tree["columns"] = list(df.columns)
        self.tree["show"] = "headings"
        
        for col in df.columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120, anchor="w")

        # Add rows
        for index, row in df.iterrows():
            self.tree.insert("", "end", values=list(row))

if __name__ == "__main__":
    root = tk.Tk()
    app = CSVPreviewer(root)
    root.mainloop()
