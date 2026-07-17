# ============================================================
# tracking_module.py
# Tracking Table CRUD Operations — Tkinter Frame
# ============================================================

import tkinter as tk
from tkinter import ttk, messagebox
from db_config import get_connection


class TrackingModule(tk.Frame):
    """
    GUI Frame for managing Tracking records.
    Tracks a parcel's location throughout its delivery journey.
    """

    DELIVERY_STATUSES = ["Processing", "Dispatched", "In Transit", "Out for Delivery", "Delivered", "Returned"]

    def __init__(self, parent):
        super().__init__(parent, bg="#1a1a2e")
        self.selected_id = None
        self._build_ui()
        self.refresh_table()

    def _build_ui(self):
        tk.Label(
            self, text="📍  Tracking Management",
            font=("Segoe UI", 16, "bold"),
            bg="#1a1a2e", fg="#2ecc71"
        ).grid(row=0, column=0, columnspan=2, pady=(10, 6), padx=10, sticky="w")

        # ── Form ──────────────────────────────────────────────
        form_frame = tk.LabelFrame(
            self, text="Tracking Details", bg="#16213e",
            fg="#a8b2d8", font=("Segoe UI", 10, "bold"),
            bd=2, relief="groove"
        )
        form_frame.grid(row=1, column=0, padx=(10, 5), pady=5, sticky="nsew")

        self.entries = {}
        text_fields = [
            ("Parcel ID",       "Parcel ID"),
            ("Route ID",        "Route ID"),
            ("Current Location","Current Location"),
            ("Tracking Date\n(YYYY-MM-DD HH:MM:SS)", "Tracking Date"),
        ]
        for i, (label, key) in enumerate(text_fields):
            tk.Label(form_frame, text=label + ":", bg="#16213e",
                     fg="#ccd6f6", font=("Segoe UI", 9)
                     ).grid(row=i, column=0, sticky="w", padx=10, pady=4)
            entry = tk.Entry(form_frame, width=28, bg="#0f3460",
                fg="white", insertbackground="white",
                font=("Segoe UI", 9), relief="flat", bd=5)
            entry.grid(row=i, column=1, padx=10, pady=4)
            self.entries[key] = entry

        # Delivery Status dropdown
        tk.Label(form_frame, text="Delivery Status:", bg="#16213e",
                 fg="#ccd6f6", font=("Segoe UI", 9)
                 ).grid(row=4, column=0, sticky="w", padx=10, pady=4)
        self.status_var = tk.StringVar(value=self.DELIVERY_STATUSES[0])
        status_cb = ttk.Combobox(form_frame, textvariable=self.status_var,
                                  values=self.DELIVERY_STATUSES, width=26, state="readonly")
        status_cb.grid(row=4, column=1, padx=10, pady=4)

        # Buttons
        btn_frame = tk.Frame(form_frame, bg="#16213e")
        btn_frame.grid(row=5, column=0, columnspan=2, pady=10)
        for text, color, cmd in [
            ("➕ Add",    "#2ecc71", self.add_record),
            ("✏️ Update", "#f7c59f", self.update_record),
            ("🗑 Delete",  "#e94560", self.delete_record),
            ("🔄 Clear",   "#a8b2d8", self.clear_form),
        ]:
            tk.Button(btn_frame, text=text, bg=color, fg="#1a1a2e",
                font=("Segoe UI", 9, "bold"), relief="flat",
                cursor="hand2", width=11, command=cmd, pady=4
            ).pack(side="left", padx=4)

        # ── Table ─────────────────────────────────────────────
        table_frame = tk.LabelFrame(
            self, text="Tracking Records", bg="#16213e",
            fg="#a8b2d8", font=("Segoe UI", 10, "bold"),
            bd=2, relief="groove"
        )
        table_frame.grid(row=1, column=1, padx=(5, 10), pady=5, sticky="nsew")

        cols = ("ID", "Parcel ID", "Route ID", "Current Location", "Tracking Date", "Status")
        self.tree = ttk.Treeview(table_frame, columns=cols, show="headings", height=14)

        style = ttk.Style()
        style.configure("Treeview.Heading",
            background="#2ecc71", foreground="#1a1a2e",
            font=("Segoe UI", 9, "bold")
        )

        col_widths = [40, 70, 65, 160, 145, 110]
        for col, w in zip(cols, col_widths):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=w, anchor="center")

        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        self.tree.pack(fill="both", expand=True, padx=5, pady=5)
        self.tree.bind("<<TreeviewSelect>>", self.on_row_select)

        tk.Button(
            table_frame, text="🔄 Refresh Table",
            bg="#0f3460", fg="#2ecc71",
            font=("Segoe UI", 9, "bold"), relief="flat",
            cursor="hand2", command=self.refresh_table
        ).pack(pady=(0, 5))

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=3)
        self.grid_rowconfigure(1, weight=1)

    # ── CRUD ─────────────────────────────────────────────────
    def add_record(self):
        data = self._get_form_data()
        if not data:
            return
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                """INSERT INTO Tracking (parcel_id, route_id, current_location, tracking_date, delivery_status)
                   VALUES (%s, %s, %s, %s, %s)""", data
            )
            conn.commit()
            messagebox.showinfo("Success", "✅ Tracking record added!")
            self.clear_form()
            self.refresh_table()
        except Exception as e:
            messagebox.showerror("Error", f"❌ Failed to add tracking:\n{e}")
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
                """UPDATE Tracking SET parcel_id=%s, route_id=%s, current_location=%s,
                   tracking_date=%s, delivery_status=%s WHERE tracking_id=%s""",
                (*data, self.selected_id)
            )
            conn.commit()
            messagebox.showinfo("Success", "✅ Tracking record updated!")
            self.clear_form()
            self.refresh_table()
        except Exception as e:
            messagebox.showerror("Error", f"❌ Failed to update tracking:\n{e}")
        finally:
            if conn:
                conn.close()

    def delete_record(self):
        if not self.selected_id:
            messagebox.showwarning("Warning", "⚠️ Please select a record to delete.")
            return
        if not messagebox.askyesno("Confirm Delete", "🗑 Delete this tracking record?"):
            return
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM Tracking WHERE tracking_id=%s", (self.selected_id,))
            conn.commit()
            messagebox.showinfo("Success", "✅ Tracking record deleted!")
            self.clear_form()
            self.refresh_table()
        except Exception as e:
            messagebox.showerror("Error", f"❌ Failed to delete tracking:\n{e}")
        finally:
            if conn:
                conn.close()

    def refresh_table(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("""
                SELECT tracking_id, parcel_id, route_id,
                       current_location, tracking_date, delivery_status
                FROM Tracking
                ORDER BY tracking_date DESC
            """)
            for row in cursor.fetchall():
                self.tree.insert("", "end", values=row)
        except Exception as e:
            messagebox.showerror("DB Error", f"❌ Cannot fetch data:\n{e}")
        finally:
            if conn:
                conn.close()

    def _get_form_data(self):
        pid      = self.entries["Parcel ID"].get().strip()
        rid      = self.entries["Route ID"].get().strip()
        location = self.entries["Current Location"].get().strip()
        tdate    = self.entries["Tracking Date"].get().strip()
        status   = self.status_var.get()

        if not all([pid, rid, location, tdate]):
            messagebox.showwarning("Validation", "⚠️ Please fill all required fields.")
            return None
        return (pid, rid, location, tdate, status)

    def on_row_select(self, event):
        selected = self.tree.selection()
        if selected:
            values = self.tree.item(selected[0])["values"]
            self.selected_id = values[0]
            keys = ["Parcel ID", "Route ID", "Current Location", "Tracking Date"]
            for key, val in zip(keys, values[1:5]):
                self.entries[key].delete(0, tk.END)
                self.entries[key].insert(0, val)
            self.status_var.set(values[5])

    def clear_form(self):
        self.selected_id = None
        for entry in self.entries.values():
            entry.delete(0, tk.END)
        self.status_var.set(self.DELIVERY_STATUSES[0])
