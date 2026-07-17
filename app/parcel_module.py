# ============================================================
# parcel_module.py
# Parcel Table CRUD Operations — Tkinter Frame
# ============================================================

import tkinter as tk
from tkinter import ttk, messagebox
from db_config import get_connection


class ParcelModule(tk.Frame):
    """
    GUI Frame for managing Parcel records.
    Parcels link Sender → Receiver with weight, type, dates, status.
    """

    PARCEL_TYPES   = ["Document", "Electronics", "Clothing", "Gift", "Perishable", "Books", "Other"]
    PARCEL_STATUSES = ["Pending", "Ready to Dispatch", "Dispatched", "In Transit", "Delivered", "Cancelled"]

    def __init__(self, parent):
        super().__init__(parent, bg="#1a1a2e")
        self.selected_id = None
        self._build_ui()
        self.refresh_table()

    def _build_ui(self):
        tk.Label(
            self, text="📫  Parcel Management",
            font=("Segoe UI", 16, "bold"),
            bg="#1a1a2e", fg="#f7c59f"
        ).grid(row=0, column=0, columnspan=2, pady=(10, 6), padx=10, sticky="w")

        # ── Form ──────────────────────────────────────────────
        form_frame = tk.LabelFrame(
            self, text="Parcel Details", bg="#16213e",
            fg="#a8b2d8", font=("Segoe UI", 10, "bold"),
            bd=2, relief="groove"
        )
        form_frame.grid(row=1, column=0, padx=(10, 5), pady=5, sticky="nsew")

        self.entries = {}

        # Sender ID
        tk.Label(form_frame, text="Sender ID:", bg="#16213e",
                 fg="#ccd6f6", font=("Segoe UI", 9)).grid(row=0, column=0, sticky="w", padx=10, pady=4)
        self.entries["Sender ID"] = tk.Entry(form_frame, width=28, bg="#0f3460",
            fg="white", insertbackground="white", font=("Segoe UI", 9), relief="flat", bd=5)
        self.entries["Sender ID"].grid(row=0, column=1, padx=10, pady=4)

        # Receiver ID
        tk.Label(form_frame, text="Receiver ID:", bg="#16213e",
                 fg="#ccd6f6", font=("Segoe UI", 9)).grid(row=1, column=0, sticky="w", padx=10, pady=4)
        self.entries["Receiver ID"] = tk.Entry(form_frame, width=28, bg="#0f3460",
            fg="white", insertbackground="white", font=("Segoe UI", 9), relief="flat", bd=5)
        self.entries["Receiver ID"].grid(row=1, column=1, padx=10, pady=4)

        # Weight
        tk.Label(form_frame, text="Weight (kg):", bg="#16213e",
                 fg="#ccd6f6", font=("Segoe UI", 9)).grid(row=2, column=0, sticky="w", padx=10, pady=4)
        self.entries["Weight"] = tk.Entry(form_frame, width=28, bg="#0f3460",
            fg="white", insertbackground="white", font=("Segoe UI", 9), relief="flat", bd=5)
        self.entries["Weight"].grid(row=2, column=1, padx=10, pady=4)

        # Type (Combobox)
        tk.Label(form_frame, text="Parcel Type:", bg="#16213e",
                 fg="#ccd6f6", font=("Segoe UI", 9)).grid(row=3, column=0, sticky="w", padx=10, pady=4)
        self.type_var = tk.StringVar(value=self.PARCEL_TYPES[0])
        type_cb = ttk.Combobox(form_frame, textvariable=self.type_var,
                               values=self.PARCEL_TYPES, width=26, state="readonly")
        type_cb.grid(row=3, column=1, padx=10, pady=4)

        # Dispatch Date
        tk.Label(form_frame, text="Dispatch Date (YYYY-MM-DD):", bg="#16213e",
                 fg="#ccd6f6", font=("Segoe UI", 9)).grid(row=4, column=0, sticky="w", padx=10, pady=4)
        self.entries["Dispatch Date"] = tk.Entry(form_frame, width=28, bg="#0f3460",
            fg="white", insertbackground="white", font=("Segoe UI", 9), relief="flat", bd=5)
        self.entries["Dispatch Date"].grid(row=4, column=1, padx=10, pady=4)

        # Delivery Date
        tk.Label(form_frame, text="Delivery Date (YYYY-MM-DD):", bg="#16213e",
                 fg="#ccd6f6", font=("Segoe UI", 9)).grid(row=5, column=0, sticky="w", padx=10, pady=4)
        self.entries["Delivery Date"] = tk.Entry(form_frame, width=28, bg="#0f3460",
            fg="white", insertbackground="white", font=("Segoe UI", 9), relief="flat", bd=5)
        self.entries["Delivery Date"].grid(row=5, column=1, padx=10, pady=4)

        # Status (Combobox)
        tk.Label(form_frame, text="Status:", bg="#16213e",
                 fg="#ccd6f6", font=("Segoe UI", 9)).grid(row=6, column=0, sticky="w", padx=10, pady=4)
        self.status_var = tk.StringVar(value=self.PARCEL_STATUSES[0])
        status_cb = ttk.Combobox(form_frame, textvariable=self.status_var,
                                  values=self.PARCEL_STATUSES, width=26, state="readonly")
        status_cb.grid(row=6, column=1, padx=10, pady=4)

        # Notes
        tk.Label(form_frame, text="Notes:", bg="#16213e",
                 fg="#ccd6f6", font=("Segoe UI", 9)).grid(row=7, column=0, sticky="w", padx=10, pady=4)
        self.notes_text = tk.Entry(form_frame, width=28, bg="#0f3460",
            fg="white", insertbackground="white", font=("Segoe UI", 9), relief="flat", bd=5)
        self.notes_text.grid(row=7, column=1, padx=10, pady=4)

        # Buttons
        btn_frame = tk.Frame(form_frame, bg="#16213e")
        btn_frame.grid(row=8, column=0, columnspan=2, pady=10)

        for text, color, cmd in [
            ("➕ Add",    "#f7c59f", self.add_record),
            ("✏️ Update", "#4ecca3", self.update_record),
            ("🗑 Delete",  "#e94560", self.delete_record),
            ("🔄 Clear",   "#a8b2d8", self.clear_form),
        ]:
            tk.Button(btn_frame, text=text, bg=color, fg="#1a1a2e",
                font=("Segoe UI", 9, "bold"), relief="flat",
                cursor="hand2", width=11, command=cmd, pady=4
            ).pack(side="left", padx=4)

        # ── Table ─────────────────────────────────────────────
        table_frame = tk.LabelFrame(
            self, text="Parcel Records", bg="#16213e",
            fg="#a8b2d8", font=("Segoe UI", 10, "bold"),
            bd=2, relief="groove"
        )
        table_frame.grid(row=1, column=1, padx=(5, 10), pady=5, sticky="nsew")

        cols = ("ID", "Sender", "Receiver", "Weight", "Type", "Dispatch", "Delivery", "Status")
        self.tree = ttk.Treeview(table_frame, columns=cols, show="headings", height=14)

        style = ttk.Style()
        style.configure("Treeview.Heading",
            background="#f7c59f", foreground="#1a1a2e",
            font=("Segoe UI", 9, "bold")
        )

        col_widths = [40, 60, 65, 60, 90, 90, 90, 100]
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
            bg="#0f3460", fg="#f7c59f",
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
                """INSERT INTO Parcel (sender_id, receiver_id, weight, type,
                   dispatch_date, delivery_date, status, notes)
                   VALUES (%s, %s, %s, %s, %s, %s, %s, %s)""", data
            )
            conn.commit()
            messagebox.showinfo("Success", "✅ Parcel added successfully!")
            self.clear_form()
            self.refresh_table()
        except Exception as e:
            messagebox.showerror("Error", f"❌ Failed to add parcel:\n{e}")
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
                """UPDATE Parcel SET sender_id=%s, receiver_id=%s, weight=%s, type=%s,
                   dispatch_date=%s, delivery_date=%s, status=%s, notes=%s
                   WHERE parcel_id=%s""",
                (*data, self.selected_id)
            )
            conn.commit()
            messagebox.showinfo("Success", "✅ Parcel updated successfully!")
            self.clear_form()
            self.refresh_table()
        except Exception as e:
            messagebox.showerror("Error", f"❌ Failed to update parcel:\n{e}")
        finally:
            if conn:
                conn.close()

    def delete_record(self):
        if not self.selected_id:
            messagebox.showwarning("Warning", "⚠️ Please select a record to delete.")
            return
        if not messagebox.askyesno("Confirm Delete",
                "🗑 Delete this parcel? Payment & tracking records will also be removed!"):
            return
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM Parcel WHERE parcel_id=%s", (self.selected_id,))
            conn.commit()
            messagebox.showinfo("Success", "✅ Parcel deleted successfully!")
            self.clear_form()
            self.refresh_table()
        except Exception as e:
            messagebox.showerror("Error", f"❌ Failed to delete parcel:\n{e}")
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
                SELECT p.parcel_id, s.name, r.name, p.weight, p.type,
                       p.dispatch_date, IFNULL(p.delivery_date,'—'), p.status
                FROM Parcel p
                JOIN Sender s ON p.sender_id = s.sender_id
                JOIN Receiver r ON p.receiver_id = r.receiver_id
            """)
            for row in cursor.fetchall():
                self.tree.insert("", "end", values=row)
        except Exception as e:
            messagebox.showerror("DB Error", f"❌ Cannot fetch data:\n{e}")
        finally:
            if conn:
                conn.close()

    def _get_form_data(self):
        sid    = self.entries["Sender ID"].get().strip()
        rid    = self.entries["Receiver ID"].get().strip()
        weight = self.entries["Weight"].get().strip()
        ptype  = self.type_var.get()
        disp   = self.entries["Dispatch Date"].get().strip()
        deliv  = self.entries["Delivery Date"].get().strip() or None
        status = self.status_var.get()
        notes  = self.notes_text.get().strip() or None

        if not all([sid, rid, weight, ptype, disp]):
            messagebox.showwarning("Validation", "⚠️ Fill all required fields.")
            return None
        try:
            float(weight)
        except ValueError:
            messagebox.showwarning("Validation", "⚠️ Weight must be a number.")
            return None
        return (sid, rid, weight, ptype, disp, deliv, status, notes)

    def on_row_select(self, event):
        selected = self.tree.selection()
        if selected:
            values = self.tree.item(selected[0])["values"]
            self.selected_id = values[0]
            # Fetch full row for form population
            try:
                conn = get_connection()
                cursor = conn.cursor()
                cursor.execute(
                    "SELECT sender_id,receiver_id,weight,type,dispatch_date,delivery_date,status,IFNULL(notes,'') FROM Parcel WHERE parcel_id=%s",
                    (self.selected_id,)
                )
                row = cursor.fetchone()
                if row:
                    keys = ["Sender ID","Receiver ID","Weight","Dispatch Date","Delivery Date"]
                    for key, val in zip(keys, [row[0],row[1],row[2],row[4],row[5]]):
                        self.entries[key].delete(0, tk.END)
                        self.entries[key].insert(0, val if val else "")
                    self.type_var.set(row[3])
                    self.status_var.set(row[6])
                    self.notes_text.delete(0, tk.END)
                    self.notes_text.insert(0, row[7])
            except Exception as e:
                messagebox.showerror("Error", str(e))
            finally:
                if conn:
                    conn.close()

    def clear_form(self):
        self.selected_id = None
        for entry in self.entries.values():
            entry.delete(0, tk.END)
        self.type_var.set(self.PARCEL_TYPES[0])
        self.status_var.set(self.PARCEL_STATUSES[0])
        self.notes_text.delete(0, tk.END)
