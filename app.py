import customtkinter as ctk
import sqlite3
from tkinter import filedialog, messagebox
import tkinter.ttk as ttk
import os

class SimpleSQLiteManager(ctk.CTk):
    """A simple SQLite database manager with GUI - all in one class"""
    
    def __init__(self):
        super().__init__()
        
        # Window setup
        self.title("Simple SQLite Manager")
        self.geometry("1000x700")
        
        # Database connection variable
        self.db_connection = None
        
        # Create the interface
        self.setup_ui()
    
    def setup_ui(self):
        """Build the entire user interface"""
        
        # Create tabs for different sections
        tabview = ctk.CTkTabview(self)
        tabview.pack(padx=10, pady=10, fill="both", expand=True)
        
        # Tab 1: Connect to database
        tab_connect = tabview.add("Connect")
        self.build_connect_tab(tab_connect)
        
        # Tab 2: Browse and edit data
        tab_explorer = tabview.add("Explorer")
        self.build_explorer_tab(tab_explorer)
    
    def build_connect_tab(self, parent):
        """Create the connection tab with buttons to open/create databases"""
        frame = ctk.CTkFrame(parent)
        frame.pack(padx=20, pady=20, fill="both", expand=True)
        
        # Button to create a new database file
        ctk.CTkButton(frame, text="Create New Database File", 
                     command=self.create_new_database).pack(pady=10)
        
        # Button to open an existing database file
        ctk.CTkButton(frame, text="Open Existing Database File", 
                     command=self.open_existing_database).pack(pady=10)
        
        # Label showing connection status
        self.status_label = ctk.CTkLabel(frame, text="Status: Not Connected", wraplength=400)
        self.status_label.pack(pady=20)
    
    def build_explorer_tab(self, parent):
        """Create the explorer tab with table viewer and editing tools"""
        main_frame = ctk.CTkFrame(parent)
        main_frame.pack(padx=10, pady=10, fill="both", expand=True)
        
        # Top section: Table selector and action buttons
        top_frame = ctk.CTkFrame(main_frame)
        top_frame.pack(padx=10, pady=5, fill="x")
        
        ctk.CTkLabel(top_frame, text="Table:").pack(side="left", padx=5)
        
        # Dropdown to select which table to view
        self.table_dropdown = ctk.CTkOptionMenu(top_frame, values=[""], 
                                               command=self.display_table)
        self.table_dropdown.pack(side="left", padx=5)
        
        # Button to refresh the list of tables
        ctk.CTkButton(top_frame, text="🔄 Refresh", 
                     command=self.refresh_tables).pack(side="left", padx=10)
        
        # Button to create a new table
        ctk.CTkButton(top_frame, text="Create New Table", 
                     command=self.create_table_dialog).pack(side="left", padx=5)
        
        # Middle section: Data grid display
        grid_frame = ctk.CTkFrame(main_frame)
        grid_frame.pack(padx=10, pady=5, fill="both", expand=True)
        
        # Tree widget to display data in a table format
        self.data_grid = ttk.Treeview(grid_frame, show='headings')
        
        # Add scrollbars to the data grid
        v_scroll = ttk.Scrollbar(grid_frame, orient="vertical", command=self.data_grid.yview)
        h_scroll = ttk.Scrollbar(grid_frame, orient="horizontal", command=self.data_grid.xview)
        self.data_grid.configure(yscrollcommand=v_scroll.set, xscrollcommand=h_scroll.set)
        
        v_scroll.pack(side='right', fill='y')
        h_scroll.pack(side='bottom', fill='x')
        self.data_grid.pack(pady=10, fill="both", expand=True)
        
        # Bottom section: Action buttons
        bottom_frame = ctk.CTkFrame(main_frame)
        bottom_frame.pack(padx=10, pady=5, fill="x")
        
        ctk.CTkButton(bottom_frame, text="Add Row", 
                     command=self.add_row_dialog).pack(side="left", padx=5)
        ctk.CTkButton(bottom_frame, text="Add Column", 
                     command=self.add_column_dialog).pack(side="left", padx=5)
        ctk.CTkButton(bottom_frame, text="Export Selected to TXT", 
                     command=self.export_to_txt).pack(side="left", padx=5)
    
    # === DATABASE CONNECTION FUNCTIONS ===
    
    def create_new_database(self):
        """Let user create and connect to a new database file"""
        path = filedialog.asksaveasfilename(
            defaultextension=".db",
            filetypes=[("SQLite Databases", "*.db"), ("All files", "*.*")]
        )
        if path:
            self.connect_database(path)
    
    def open_existing_database(self):
        """Let user select and connect to an existing database file"""
        path = filedialog.askopenfilename(
            filetypes=[("SQLite Databases", "*.db"), ("All files", "*.*")]
        )
        if path:
            self.connect_database(path)
    
    def connect_database(self, path):
        """Connect to the database at the given path"""
        try:
            # Create connection to the database file
            self.db_connection = sqlite3.connect(path)
            
            # Update status label
            filename = os.path.basename(path)
            self.status_label.configure(text=f"Status: Connected to {filename}")
            
            messagebox.showinfo("Success", f"Connected to:\n{filename}")
            
            # Load the list of tables
            self.refresh_tables()
            
        except sqlite3.Error as e:
            messagebox.showerror("Error", f"Connection failed: {e}")
    
    # === TABLE VIEWING FUNCTIONS ===
    
    def refresh_tables(self):
        """Get list of tables from database and update dropdown"""
        if not self.db_connection:
            messagebox.showwarning("Warning", "Not connected to any database.")
            return
        
        # Query to get all table names from database
        cursor = self.db_connection.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = [row[0] for row in cursor.fetchall()]
        
        # Update the dropdown menu
        if tables:
            self.table_dropdown.configure(values=tables)
            self.table_dropdown.set(tables[0])
            self.display_table(tables[0])
        else:
            self.table_dropdown.configure(values=[""])
            self.table_dropdown.set("")
            self.clear_grid()
    
    def display_table(self, table_name):
        """Show the data from the selected table in the grid"""
        if not table_name or not self.db_connection:
            self.clear_grid()
            return
        
        # Get all data from the table
        cursor = self.db_connection.cursor()
        cursor.execute(f"SELECT * FROM {table_name}")
        
        # Get column names
        columns = [desc[0] for desc in cursor.description]
        rows = cursor.fetchall()
        
        # Clear the grid and set up new columns
        self.clear_grid()
        self.data_grid["columns"] = columns
        
        # Create column headers
        for col in columns:
            self.data_grid.heading(col, text=col)
            self.data_grid.column(col, anchor="w", minwidth=100, width=150)
        
        # Insert all rows into the grid
        for row in rows:
            self.data_grid.insert("", "end", values=row)
    
    def clear_grid(self):
        """Remove all data from the grid display"""
        self.data_grid.delete(*self.data_grid.get_children())
        self.data_grid["columns"] = []
    
    # === TABLE CREATION FUNCTION ===
    
    def create_table_dialog(self):
        """Open a dialog to create a new table"""
        if not self.db_connection:
            messagebox.showwarning("Warning", "Connect to a database first.")
            return
        
        # Create dialog window
        dialog = ctk.CTkToplevel(self)
        dialog.title("Create New Table")
        dialog.geometry("500x400")
        
        # Input for table name
        name_frame = ctk.CTkFrame(dialog)
        name_frame.pack(padx=10, pady=10, fill="x")
        ctk.CTkLabel(name_frame, text="Table Name:").pack(side="left", padx=5)
        table_name_input = ctk.CTkEntry(name_frame)
        table_name_input.pack(side="left", padx=5, fill="x", expand=True)
        
        # Scrollable area for column definitions
        columns_area = ctk.CTkScrollableFrame(dialog, label_text="Columns")
        columns_area.pack(padx=10, pady=10, fill="both", expand=True)
        
        # List to store all column input widgets
        column_inputs = []
        
        def add_column_input():
            """Add a new row of inputs for defining a column"""
            row = ctk.CTkFrame(columns_area)
            row.pack(fill="x", pady=2)
            
            # Input for column name
            name = ctk.CTkEntry(row, placeholder_text="Column Name")
            name.pack(side="left", padx=5, expand=True, fill="x")
            
            # Input for data type
            dtype = ctk.CTkEntry(row, placeholder_text="Type (TEXT, INTEGER, etc.)")
            dtype.pack(side="left", padx=5, expand=True, fill="x")
            
            column_inputs.append((name, dtype))
        
        # Start with one column input
        add_column_input()
        
        # Bottom buttons
        button_frame = ctk.CTkFrame(dialog)
        button_frame.pack(padx=10, pady=10, fill="x")
        
        ctk.CTkButton(button_frame, text="Add Another Column", 
                     command=add_column_input).pack(side="left")
        
        def save_table():
            """Collect inputs and create the table"""
            table_name = table_name_input.get()
            if not table_name:
                messagebox.showerror("Error", "Table name required.", parent=dialog)
                return
            
            # Collect all column definitions
            columns = []
            for name_input, type_input in column_inputs:
                name = name_input.get()
                dtype = type_input.get() or "TEXT"
                if name:
                    columns.append((name, dtype))
            
            if not columns:
                messagebox.showerror("Error", "Add at least one column.", parent=dialog)
                return
            
            # Build and execute CREATE TABLE query
            try:
                cursor = self.db_connection.cursor()
                cols_string = ", ".join([f"'{name}' {dtype}" for name, dtype in columns])
                query = f"CREATE TABLE IF NOT EXISTS '{table_name}' ({cols_string})"
                cursor.execute(query)
                self.db_connection.commit()
                
                messagebox.showinfo("Success", f"Table '{table_name}' created!", parent=dialog)
                self.refresh_tables()
                dialog.destroy()
                
            except sqlite3.Error as e:
                messagebox.showerror("Error", f"Failed to create table: {e}", parent=dialog)
        
        ctk.CTkButton(button_frame, text="Create Table", 
                     command=save_table).pack(side="right")
    
    # === COLUMN ADDING FUNCTION ===
    
    def add_column_dialog(self):
        """Open a dialog to add a new column to existing table"""
        table_name = self.table_dropdown.get()
        if not table_name:
            messagebox.showwarning("Warning", "Select a table first.")
            return
        
        # Create dialog window
        dialog = ctk.CTkToplevel(self)
        dialog.title("Add New Column")
        dialog.geometry("300x200")
        
        # Input for column name
        ctk.CTkLabel(dialog, text="Column Name:").pack(padx=20, pady=(10, 0))
        name_input = ctk.CTkEntry(dialog)
        name_input.pack(padx=20, pady=5)
        
        # Input for data type
        ctk.CTkLabel(dialog, text="Column Type:").pack(padx=20, pady=(10, 0))
        type_input = ctk.CTkEntry(dialog, placeholder_text="e.g. TEXT, INTEGER")
        type_input.pack(padx=20, pady=5)
        
        def save_column():
            """Add the column to the table"""
            name = name_input.get()
            dtype = type_input.get() or "TEXT"
            
            if not name:
                messagebox.showerror("Error", "Column name required.", parent=dialog)
                return
            
            try:
                cursor = self.db_connection.cursor()
                query = f"ALTER TABLE {table_name} ADD COLUMN '{name}' {dtype}"
                cursor.execute(query)
                self.db_connection.commit()
                
                messagebox.showinfo("Success", "Column added!", parent=dialog)
                self.display_table(table_name)
                dialog.destroy()
                
            except sqlite3.Error as e:
                messagebox.showerror("Error", f"Failed to add column: {e}", parent=dialog)
        
        ctk.CTkButton(dialog, text="Save Column", command=save_column).pack(pady=10)
    
    # === ROW ADDING FUNCTION ===
    
    def add_row_dialog(self):
        """Open a dialog to add a new row to the table"""
        table_name = self.table_dropdown.get()
        if not table_name:
            messagebox.showwarning("Warning", "Select a table first.")
            return
        
        # Get column names
        columns = self.data_grid["columns"]
        
        # Create dialog window
        dialog = ctk.CTkToplevel(self)
        dialog.title("Add New Row")
        
        # Create input field for each column
        inputs = []
        for col in columns:
            frame = ctk.CTkFrame(dialog)
            frame.pack(padx=10, pady=5, fill="x")
            ctk.CTkLabel(frame, text=f"{col}:").pack(side="left", padx=5)
            entry = ctk.CTkEntry(frame)
            entry.pack(side="left", padx=5, fill="x", expand=True)
            inputs.append(entry)
        
        def save_row():
            """Insert the new row into the table"""
            values = [entry.get() for entry in inputs]
            
            try:
                cursor = self.db_connection.cursor()
                placeholders = ", ".join(["?"] * len(values))
                query = f"INSERT INTO {table_name} VALUES ({placeholders})"
                cursor.execute(query, values)
                self.db_connection.commit()
                
                messagebox.showinfo("Success", "Row added!", parent=dialog)
                self.display_table(table_name)
                dialog.destroy()
                
            except sqlite3.Error as e:
                messagebox.showerror("Error", f"Failed to add row: {e}", parent=dialog)
        
        ctk.CTkButton(dialog, text="Save Row", command=save_row).pack(pady=10)
    
    # === EXPORT FUNCTION ===
    
    def export_to_txt(self):
        """Export selected rows to a text file"""
        selected = self.data_grid.selection()
        if not selected:
            messagebox.showwarning("Warning", "Select at least one row to export.")
            return
        
        # Ask where to save the file
        filepath = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt"), ("All files", "*.*")]
        )
        if not filepath:
            return
        
        # Write data to file
        try:
            with open(filepath, 'w') as f:
                # Write column headers
                columns = self.data_grid["columns"]
                f.write(", ".join(columns) + "\n")
                
                # Write each selected row
                for item in selected:
                    values = self.data_grid.item(item)['values']
                    line = ", ".join(map(str, values))
                    f.write(line + "\n")
            
            messagebox.showinfo("Success", f"Exported {len(selected)} row(s).")
            
        except Exception as e:
            messagebox.showerror("Error", f"Export failed: {e}")

# Run the application
if __name__ == "__main__":
    app = SimpleSQLiteManager()
    app.mainloop()