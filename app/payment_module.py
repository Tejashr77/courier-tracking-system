# ============================================================
# payment_module.py
# Payment Table CRUD Operations — Tkinter Frame
# ============================================================

import tkinter as tk
from tkinter import ttk, messagebox
from db_config import get_connection


class PaymentModule(tk.Frame):
    """
    GUI Frame for managing Payment records.
    Supports: Add, Edit, Delete, Refresh (CRUD)
    Payment status change triggers auto-update on Parcel via DB trigger.
    """

    PAYMENT_MODES    = ["Cash", "Card", "UPI", "Net Banking", "Cheque"]
    PAYMENT_STATUSES = ["Pending", "Paid", "Failed", "Refunded"]

    def __init__(self, parent):
        super().__init__(parent, bg="#1a1a2e")
        self.selected_id = None
        self._build_ui()
        self.refresh_table()

    def _build_ui(self):
        tk.Label(
            self, text="💳  Payment Management",
            font=("Segoe UI", 16, "bold"),
            bg="#1a1a2e", fg="#e74c3c"
        ).grid(row=0, column=0, columnspan=2, pady=(10, 6), padx=10, sticky="w")

        # ── Form ──────────────────────────────────────────────
        form_frame = tk.LabelFrame(
            self, text="Payment Details", bg="#16213e",
            fg="#a8b2d8", font=("Segoe UI", 10, "bold"),
            bd=2, relief="groove"
        )
        form_frame.grid(row=1, column=0, padx=(10, 5), pady=5, sticky="nsew")

        self.entries = {}

        # Parcel ID
        tk.Label(form_frame, text="Parcel ID:", bg="#16213e",
                 fg="#ccd6f6", font=("Segoe UI", 9)).grid(row=0, column=0, sticky="w", padx=10, pady=4)
        self.entries["Parcel ID"] = tk.Entry(form_frame, width=28, bg="#0f3460",
            fg="white", insertbackground="white", font=("Segoe UI", 9), relief="flat", bd=5)
        self.entries["Parcel ID"].grid(row=0, column=1, padx=10, pady=4)

        # Amount
        tk.Label(form_frame, text="Amount (₹):", bg="#16213e",
                 fg="#ccd6f6", font=("Segoe UI", 9)).grid(row=1, column=0, sticky="w", padx=10, pady=4)
        self.entries["Amount"] = tk.Entry(form_frame, width=28, bg="#0f3460",
            fg="white", insertbackground="white", font=("Segoe UI", 9), relief="flat", bd=5)
        self.entries["Amount"].grid(row=1, column=1, padx=10, pady=4)

        # Payment Mode
        tk.Label(form_frame, text="Payment Mode:", bg="#16213e",
                 fg="#ccd6f6", font=("Segoe UI", 9)).grid(row=2, column=0, sticky="w", padx=10, pady=4)
        self.mode_var = tk.StringVar(value=self.PAYMENT_MODES[0])
        mode_cb = ttk.Combobox(form_frame, textvariable=self.mode_var,
                               values=self.PAYMENT_MODES, width=26, state="readonly")
        mode_cb.grid(row=2, column=1, padx=10, pady=4)

        # Payment Status
        tk.Label(form_frame, text="Payment Status:", bg="#16213e",
                 fg="#ccd6f6", font=("Segoe UI", 9)).grid(row=3, column=0, sticky="w", padx=10, pady=4)
        self.status_var = tk.StringVar(value=self.PAYMENT_STATUSES[0])
        status_cb = ttk.Combobox(form_frame, textvariable=self.status_var,
                                  values=self.PAYMENT_STATUSES, width=26, state="readonly")
        status_cb.grid(row=3, column=1, padx=10, pady=4)

        # Payment Date
        tk.Label(form_frame, text="Payment Date (YYYY-MM-DD):", bg="#16213e",
                 fg="#ccd6f6", font=("Segoe UI", 9)).grid(row=4, column=0, sticky="w", padx=10, pady=4)
        self.entries["Payment Date"] = tk.Entry(form_frame, width=28, bg="#0f3460",
            fg="white", insertbackground="white", font=("Segoe UI", 9), relief="flat", bd=5)
        self.entries["Payment Date"].grid(row=4, column=1, padx=10, pady=4)

        # Trigger Note
        tk.Label(form_frame,
            text="ℹ️  Setting status to 'Paid' triggers\nauto-update on Parcel status (DB Trigger)",
            bg="#16213e", fg="#4ecca3", font=("Segoe UI", 8, "italic"),
            justify="left"
        ).grid(row=5, column=0, columnspan=2, padx=10, pady=4, sticky="w")

        # Buttons
        btn_frame = tk.Frame(form_frame, bg="#16213e")
        btn_frame.grid(row=6, column=0, columnspan=2, pady=10)
        for text, color, cmd in [
            ("➕ Add",    "#e74c3c", self.add_record),
            ("✏️ Update", "#f7c59f", self.update_record),
            ("🗑 Delete",  "#95a5a6", self.delete_record),
            ("🔄 Clear",   "#a8b2d8", self.clear_form),
        ]:
            tk.Button(btn_frame, text=text, bg=color, fg="white",
                font=("Segoe UI", 9, "bold"), relief="flat",
                cursor="hand2", width=11, command=cmd, pady=4
            ).pack(side="left", padx=4)

        # ── Table ─────────────────────────────────────────────
        table_frame = tk.LabelFrame(
            self, text="Payment Records", bg="#16213e",
            fg="#a8b2d8", font=("Segoe UI", 10, "bold"),
            bd=2, relief="groove"
        )
        table_frame.grid(row=1, column=1, padx=(5, 10), pady=5, sticky="nsew")

        cols = ("ID", "Parcel ID", "Amount (₹)", "Mode", "Status", "Payment Date")
        self.tree = ttk.Treeview(table_frame, columns=cols, show="headings", height=14)

        style = ttk.Style()
        style.configure("Treeview.Heading",
            background="#e74c3c", foreground="white",
            font=("Segoe UI", 9, "bold")
        )

        col_widths = [40, 70, 90, 100, 100, 110]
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
            bg="#0f3460", fg="#e74c3c",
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
                """INSERT INTO Payment (parcel_id, amount, payment_mode, payment_status, payment_date)
                   VALUES (%s, %s, %s, %s, %s)""", data
            )
            conn.commit()
            messagebox.showinfo("Success", "✅ Payment record added!")
            self.clear_form()
            self.refresh_table()
        except Exception as e:
            messagebox.showerror("Error", f"❌ Failed to add payment:\n{e}")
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
                """UPDATE Payment SET parcel_id=%s, amount=%s, payment_mode=%s,
                   payment_status=%s, payment_date=%s WHERE payment_id=%s""",
                (*data, self.selected_id)
            )
            conn.commit()
            messagebox.showinfo("Success", "✅ Payment updated! (Trigger may have updated Parcel status)")
            self.clear_form()
            self.refresh_table()
        except Exception as e:
            messagebox.showerror("Error", f"❌ Failed to update payment:\n{e}")
        finally:
            if conn:
                conn.close()

    def delete_record(self):
        if not self.selected_id:
            messagebox.showwarning("Warning", "⚠️ Please select a record to delete.")
            return
        if not messagebox.askyesno("Confirm Delete", "🗑 Delete this payment record?"):
            return
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM Payment WHERE payment_id=%s", (self.selected_id,))
            conn.commit()
            messagebox.showinfo("Success", "✅ Payment record deleted!")
            self.clear_form()
            self.refresh_table()
        except Exception as e:
            messagebox.showerror("Error", f"❌ Failed to delete payment:\n{e}")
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
                SELECT payment_id, parcel_id, amount, payment_mode,
                       payment_status, payment_date FROM Payment
                ORDER BY payment_date DESC
            """)
            for row in cursor.fetchall():
                self.tree.insert("", "end", values=row)
        except Exception as e:
            messagebox.showerror("DB Error", f"❌ Cannot fetch data:\n{e}")
        finally:
            if conn:
                conn.close()

    def _get_form_data(self):
        pid    = self.entries["Parcel ID"].get().strip()
        amount = self.entries["Amount"].get().strip()
        mode   = self.mode_var.get()
        status = self.status_var.get()
        pdate  = self.entries["Payment Date"].get().strip()

        if not all([pid, amount, pdate]):
            messagebox.showwarning("Validation", "⚠️ Please fill all required fields.")
            return None
        try:
            float(amount)
        except ValueError:
            messagebox.showwarning("Validation", "⚠️ Amount must be a numeric value.")
            return None
        return (pid, amount, mode, status, pdate)

    def on_row_select(self, event):
        selected = self.tree.selection()
        if selected:
            values = self.tree.item(selected[0])["values"]
            self.selected_id = values[0]
            self.entries["Parcel ID"].delete(0, tk.END)
            self.entries["Parcel ID"].insert(0, values[1])
            self.entries["Amount"].delete(0, tk.END)
            self.entries["Amount"].insert(0, values[2])
            self.mode_var.set(values[3])
            self.status_var.set(values[4])
            self.entries["Payment Date"].delete(0, tk.END)
            self.entries["Payment Date"].insert(0, values[5])

    def clear_form(self):
        self.selected_id = None
        for entry in self.entries.values():
            entry.delete(0, tk.END)
        self.mode_var.set(self.PAYMENT_MODES[0])
        self.status_var.set(self.PAYMENT_STATUSES[0])
