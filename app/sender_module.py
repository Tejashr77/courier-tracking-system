# ============================================================
# sender_module.py
# Sender Table CRUD Operations — Tkinter Frame
# ============================================================

import tkinter as tk
from tkinter import ttk, messagebox
from db_config import get_connection


class SenderModule(tk.Frame):
    """
    GUI Frame for managing Sender records.
    Supports: Add, Edit, Delete, Refresh (CRUD)
    """

    def __init__(self, parent):
        super().__init__(parent, bg="#1a1a2e")
        self.selected_id = None
        self._build_ui()
        self.refresh_table()

    # ── Build UI ──────────────────────────────────────────────
    def _build_ui(self):
        # Title
        tk.Label(
            self, text="👤  Sender Management",
            font=("Segoe UI", 16, "bold"),
            bg="#1a1a2e", fg="#e94560"
        ).grid(row=0, column=0, columnspan=2, pady=(10, 6), padx=10, sticky="w")

        # ── Left: Form ─────────────────────────────────────────
        form_frame = tk.LabelFrame(
            self, text="Sender Details", bg="#16213e",
            fg="#a8b2d8", font=("Segoe UI", 10, "bold"),
            bd=2, relief="groove"
        )
        form_frame.grid(row=1, column=0, padx=(10, 5), pady=5, sticky="nsew")

        labels = ["Name", "Phone", "Address", "City", "Pincode", "Email (optional)"]
        self.entries = {}
        for i, lbl in enumerate(labels):
            tk.Label(
                form_frame, text=lbl + ":", bg="#16213e",
                fg="#ccd6f6", font=("Segoe UI", 9)
            ).grid(row=i, column=0, sticky="w", padx=10, pady=4)
            entry = tk.Entry(
                form_frame, width=28, bg="#0f3460",
                fg="white", insertbackground="white",
                font=("Segoe UI", 9), relief="flat", bd=5
            )
            entry.grid(row=i, column=1, padx=10, pady=4, sticky="ew")
            self.entries[lbl] = entry

        # Buttons
        btn_frame = tk.Frame(form_frame, bg="#16213e")
        btn_frame.grid(row=len(labels), column=0, columnspan=2, pady=10)

        buttons = [
            ("➕ Add",    "#4ecca3", self.add_record),
            ("✏️ Update", "#f7c59f", self.update_record),
            ("🗑 Delete",  "#e94560", self.delete_record),
            ("🔄 Clear",   "#a8b2d8", self.clear_form),
        ]
        for text, color, cmd in buttons:
            tk.Button(
                btn_frame, text=text, bg=color,
                fg="#1a1a2e", font=("Segoe UI", 9, "bold"),
                relief="flat", cursor="hand2", width=11,
                command=cmd, pady=4
            ).pack(side="left", padx=4)

        # ── Right: Table ───────────────────────────────────────
        table_frame = tk.LabelFrame(
            self, text="Sender Records", bg="#16213e",
            fg="#a8b2d8", font=("Segoe UI", 10, "bold"),
            bd=2, relief="groove"
        )
        table_frame.grid(row=1, column=1, padx=(5, 10), pady=5, sticky="nsew")

        cols = ("ID", "Name", "Phone", "Address", "City", "Pincode", "Email")
        self.tree = ttk.Treeview(
            table_frame, columns=cols,
            show="headings", height=14
        )
        style = ttk.Style()
        style.theme_use("default")
        style.configure("Treeview",
            background="#0f3460", foreground="white",
            rowheight=24, fieldbackground="#0f3460",
            font=("Segoe UI", 9)
        )
        style.configure("Treeview.Heading",
            background="#e94560", foreground="white",
            font=("Segoe UI", 9, "bold")
        )
        style.map("Treeview", background=[("selected", "#4ecca3")],
                  foreground=[("selected", "#1a1a2e")])

        col_widths = [40, 130, 100, 180, 100, 70, 130]
        for col, w in zip(cols, col_widths):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=w, anchor="center")

        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        self.tree.pack(fill="both", expand=True, padx=5, pady=5)
        self.tree.bind("<<TreeviewSelect>>", self.on_row_select)

        # Refresh button
        tk.Button(
            table_frame, text="🔄 Refresh Table",
            bg="#0f3460", fg="#4ecca3",
            font=("Segoe UI", 9, "bold"),
            relief="flat", cursor="hand2",
            command=self.refresh_table
        ).pack(pady=(0, 5))

        # Grid weights
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=3)
        self.grid_rowconfigure(1, weight=1)

    # ── CRUD Operations ───────────────────────────────────────
    def add_record(self):
        data = self._get_form_data()
        if not data:
            return
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                """INSERT INTO Sender (name, phone, address, city, pincode, email)
                   VALUES (%s, %s, %s, %s, %s, %s)""",
                data
            )
            conn.commit()
            messagebox.showinfo("Success", "✅ Sender added successfully!")
            self.clear_form()
            self.refresh_table()
        except Exception as e:
            messagebox.showerror("Error", f"❌ Failed to add sender:\n{e}")
        finally:
            if conn:
                conn.close()

    def update_record(self):
        if not self.selected_id:
            messagebox.showwarning("Warning", "⚠️ Please select a record to update.")
            return
        data = self._get_form_data()
        if not data:
            return
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                """UPDATE Sender SET name=%s, phone=%s, address=%s,
                   city=%s, pincode=%s, email=%s WHERE sender_id=%s""",
                (*data, self.selected_id)
            )
            conn.commit()
            messagebox.showinfo("Success", "✅ Sender updated successfully!")
            self.clear_form()
            self.refresh_table()
        except Exception as e:
            messagebox.showerror("Error", f"❌ Failed to update sender:\n{e}")
        finally:
            if conn:
                conn.close()

    def delete_record(self):
        if not self.selected_id:
            messagebox.showwarning("Warning", "⚠️ Please select a record to delete.")
            return
        if not messagebox.askyesno("Confirm Delete",
                "🗑 Are you sure you want to delete this sender?\n"
                "All related parcels will also be deleted!"):
            return
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM Sender WHERE sender_id=%s", (self.selected_id,))
            conn.commit()
            messagebox.showinfo("Success", "✅ Sender deleted successfully!")
            self.clear_form()
            self.refresh_table()
        except Exception as e:
            messagebox.showerror("Error", f"❌ Failed to delete sender:\n{e}")
        finally:
            if conn:
                conn.close()

    def refresh_table(self):
        """Fetch all sender records from DB and populate the treeview."""
        for row in self.tree.get_children():
            self.tree.delete(row)
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT sender_id, name, phone, address, city, pincode, IFNULL(email,'') FROM Sender")
            for row in cursor.fetchall():
                self.tree.insert("", "end", values=row)
        except Exception as e:
            messagebox.showerror("DB Error", f"❌ Cannot fetch data:\n{e}")
        finally:
            if conn:
                conn.close()

    # ── Helpers ───────────────────────────────────────────────
    def _get_form_data(self):
        """Validate and return form field values."""
        name    = self.entries["Name"].get().strip()
        phone   = self.entries["Phone"].get().strip()
        address = self.entries["Address"].get().strip()
        city    = self.entries["City"].get().strip()
        pincode = self.entries["Pincode"].get().strip()
        email   = self.entries["Email (optional)"].get().strip() or None

        if not all([name, phone, address, city, pincode]):
            messagebox.showwarning("Validation", "⚠️ Please fill all required fields.")
            return None
        return (name, phone, address, city, pincode, email)

    def on_row_select(self, event):
        """Populate form when a table row is selected."""
        selected = self.tree.selection()
        if selected:
            values = self.tree.item(selected[0])["values"]
            self.selected_id = values[0]
            keys = ["Name", "Phone", "Address", "City", "Pincode", "Email (optional)"]
            for key, val in zip(keys, values[1:]):
                self.entries[key].delete(0, tk.END)
                self.entries[key].insert(0, val if val else "")

    def clear_form(self):
        """Clear all form fields and reset selection."""
        self.selected_id = None
        for entry in self.entries.values():
            entry.delete(0, tk.END)
