# ============================================================
# main.py
# Courier & Parcel Tracking System — Main Entry Point
# Frontend: Python Tkinter | Backend: MySQL
# ============================================================

import tkinter as tk
from tkinter import ttk, messagebox

# Import all module frames
from sender_module   import SenderModule
from receiver_module import ReceiverModule
from parcel_module   import ParcelModule
from route_module    import RouteModule
from tracking_module import TrackingModule
from payment_module  import PaymentModule
from db_config       import get_connection


class CourierApp(tk.Tk):
    """
    Main application window for the Courier & Parcel Tracking System.
    Uses a Notebook (tab widget) to host all 6 CRUD modules.
    """

    def __init__(self):
        super().__init__()
        self.title("📦 Courier & Parcel Tracking System")
        self.geometry("1280x760")
        self.minsize(1100, 680)
        self.configure(bg="#1a1a2e")
        self.resizable(True, True)

        # Center window on screen
        self._center_window()

        # Validate DB connection on startup
        self._check_db_connection()

        # Build the UI
        self._build_header()
        self._build_notebook()
        self._build_status_bar()

    # ── Window Helpers ────────────────────────────────────────
    def _center_window(self):
        """Center the application window on the screen."""
        self.update_idletasks()
        w, h = 1280, 760
        x = (self.winfo_screenwidth()  // 2) - (w // 2)
        y = (self.winfo_screenheight() // 2) - (h // 2)
        self.geometry(f"{w}x{h}+{x}+{y}")

    def _check_db_connection(self):
        """Try connecting to MySQL; show error and exit if it fails."""
        try:
            conn = get_connection()
            conn.close()
        except ConnectionError as e:
            messagebox.showerror("Database Connection Error", str(e))
            self.destroy()

    # ── Header ────────────────────────────────────────────────
    def _build_header(self):
        """Top banner with title and subtitle."""
        header = tk.Frame(self, bg="#0f3460", pady=10)
        header.pack(fill="x")

        # Logo + Title row
        title_row = tk.Frame(header, bg="#0f3460")
        title_row.pack()

        tk.Label(
            title_row,
            text="📦",
            font=("Segoe UI Emoji", 28),
            bg="#0f3460"
        ).pack(side="left", padx=(0, 10))

        tk.Label(
            title_row,
            text="Courier & Parcel Tracking System",
            font=("Segoe UI", 22, "bold"),
            bg="#0f3460",
            fg="#e94560"
        ).pack(side="left")

        tk.Label(
            header,
            text="Manage Senders • Receivers • Parcels • Routes • Tracking • Payments",
            font=("Segoe UI", 10),
            bg="#0f3460",
            fg="#a8b2d8"
        ).pack()

        # Horizontal divider
        tk.Frame(self, bg="#e94560", height=2).pack(fill="x")

    # ── Notebook Tabs ─────────────────────────────────────────
    def _build_notebook(self):
        """Create a tabbed notebook with all 6 modules."""
        style = ttk.Style()
        style.theme_use("default")

        # Notebook styling
        style.configure("TNotebook",
            background="#1a1a2e",
            tabmargins=[2, 5, 2, 0]
        )
        style.configure("TNotebook.Tab",
            background="#16213e",
            foreground="#a8b2d8",
            padding=[14, 8],
            font=("Segoe UI", 10, "bold")
        )
        style.map("TNotebook.Tab",
            background=[("selected", "#0f3460"), ("active", "#0f3460")],
            foreground=[("selected", "#e94560"), ("active", "#4ecca3")]
        )

        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True, padx=5, pady=5)

        # Define tabs: (label, module_class)
        tabs = [
            ("👤  Senders",   SenderModule),
            ("📦  Receivers", ReceiverModule),
            ("📫  Parcels",   ParcelModule),
            ("🗺️  Routes",    RouteModule),
            ("📍  Tracking",  TrackingModule),
            ("💳  Payments",  PaymentModule),
        ]

        self.modules = {}
        for label, ModuleClass in tabs:
            frame = ModuleClass(self.notebook)
            self.notebook.add(frame, text=label)
            self.modules[label] = frame

        # Add dashboard tab at the front
        self._add_dashboard_tab()

    def _add_dashboard_tab(self):
        """Summary dashboard showing DB record counts."""
        dash = tk.Frame(self.notebook, bg="#1a1a2e")
        self.notebook.insert(0, dash, text="🏠  Dashboard")
        self.notebook.select(0)

        # Title
        tk.Label(
            dash, text="📊  System Dashboard",
            font=("Segoe UI", 20, "bold"),
            bg="#1a1a2e", fg="#e94560"
        ).pack(pady=(30, 5))

        tk.Label(
            dash,
            text="Real-time summary from MySQL database",
            font=("Segoe UI", 11),
            bg="#1a1a2e", fg="#a8b2d8"
        ).pack(pady=(0, 30))

        # Card grid
        card_frame = tk.Frame(dash, bg="#1a1a2e")
        card_frame.pack()

        self.count_labels = {}
        cards = [
            ("Senders",   "👤", "#e94560"),
            ("Receivers", "📦", "#4ecca3"),
            ("Parcels",   "📫", "#f7c59f"),
            ("Routes",    "🗺️", "#9b59b6"),
            ("Tracking",  "📍", "#2ecc71"),
            ("Payments",  "💳", "#e74c3c"),
        ]

        for i, (name, icon, color) in enumerate(cards):
            row, col = divmod(i, 3)
            card = tk.Frame(card_frame, bg="#16213e", padx=30, pady=20,
                            relief="groove", bd=2)
            card.grid(row=row, column=col, padx=15, pady=15, ipadx=10, ipady=10)

            tk.Label(card, text=icon, font=("Segoe UI Emoji", 30),
                     bg="#16213e").pack()
            tk.Label(card, text=name, font=("Segoe UI", 12, "bold"),
                     bg="#16213e", fg=color).pack()
            count_lbl = tk.Label(card, text="—", font=("Segoe UI", 24, "bold"),
                                 bg="#16213e", fg="white")
            count_lbl.pack()
            tk.Label(card, text="records", font=("Segoe UI", 9),
                     bg="#16213e", fg="#a8b2d8").pack()
            self.count_labels[name] = count_lbl

        # Refresh button
        tk.Button(
            dash, text="🔄  Refresh Dashboard",
            bg="#e94560", fg="white",
            font=("Segoe UI", 11, "bold"),
            relief="flat", cursor="hand2",
            padx=20, pady=8,
            command=self.refresh_dashboard
        ).pack(pady=25)

        # Initial load
        self.refresh_dashboard()

    def refresh_dashboard(self):
        """Fetch row counts from all tables and update cards."""
        table_map = {
            "Senders":   "Sender",
            "Receivers": "Receiver",
            "Parcels":   "Parcel",
            "Routes":    "Route",
            "Tracking":  "Tracking",
            "Payments":  "Payment",
        }
        try:
            conn = get_connection()
            cursor = conn.cursor()
            for label, table in table_map.items():
                cursor.execute(f"SELECT COUNT(*) FROM {table}")
                count = cursor.fetchone()[0]
                self.count_labels[label].config(text=str(count))
        except Exception as e:
            messagebox.showerror("DB Error", f"❌ Cannot fetch dashboard data:\n{e}")
        finally:
            if conn:
                conn.close()

    # ── Status Bar ────────────────────────────────────────────
    def _build_status_bar(self):
        """Bottom status bar showing connection status."""
        status_bar = tk.Frame(self, bg="#0f3460", pady=4)
        status_bar.pack(fill="x", side="bottom")

        tk.Label(
            status_bar,
            text="🟢 Connected to MySQL  |  Database: courier_tracking_db  |  Courier & Parcel Tracking System © 2026",
            font=("Segoe UI", 8),
            bg="#0f3460", fg="#4ecca3"
        ).pack(side="left", padx=10)

        tk.Label(
            status_bar,
            text="Python + Tkinter  |  DBMS Mini Project",
            font=("Segoe UI", 8),
            bg="#0f3460", fg="#a8b2d8"
        ).pack(side="right", padx=10)


# ── Application Entry Point ───────────────────────────────────
if __name__ == "__main__":
    app = CourierApp()
    app.mainloop()
