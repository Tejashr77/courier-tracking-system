# 📦 Courier & Parcel Tracking System
## DBMS Mini Project | Python Tkinter + MySQL

---

## 📁 Project Structure

```
CourierTrackingSystem/
├── database/
│   └── courier_db.sql        ← Run this in MySQL first
├── app/
│   ├── main.py               ← Run this to launch the app
│   ├── db_config.py          ← Set your MySQL credentials here
│   ├── sender_module.py
│   ├── receiver_module.py
│   ├── parcel_module.py
│   ├── route_module.py
│   ├── tracking_module.py
│   └── payment_module.py
└── report/
    └── project_report.html   ← Open in browser for full report
```

---

## ⚙️ Setup Instructions

### Step 1 — Install Python Dependencies
```bash
pip install mysql-connector-python
```

### Step 2 — Setup MySQL Database
1. Open **MySQL Workbench** or **MySQL Command Line**
2. Run the SQL file:
```sql
SOURCE C:/Users/DHRUV/Downloads/PRIYANSHU/CourierTrackingSystem/database/courier_db.sql;
```

### Step 3 — Configure Database Credentials
Open `app/db_config.py` and update:
```python
DB_CONFIG = {
    "host":     "localhost",
    "user":     "root",       # ← your MySQL username
    "password": "",           # ← your MySQL password
    "database": "courier_tracking_db",
    "port":     3306
}
```

### Step 4 — Launch the Application
```bash
cd C:\Users\DHRUV\Downloads\PRIYANSHU\CourierTrackingSystem\app
python main.py
```

---

## 🗄️ Database Summary

| Table     | Records | Primary Key   | Foreign Keys          |
|-----------|---------|---------------|-----------------------|
| Sender    | 6       | sender_id     | —                     |
| Receiver  | 6       | receiver_id   | —                     |
| Parcel    | 6       | parcel_id     | sender_id, receiver_id|
| Route     | 6       | route_id      | —                     |
| Tracking  | 6       | tracking_id   | parcel_id, route_id   |
| Payment   | 6       | payment_id    | parcel_id             |

---

## 🔧 SQL Features Demonstrated

| Feature | Details |
|---------|---------|
| INSERT  | 6+ records per table |
| UPDATE  | Parcel status, payment status, sender phone |
| DELETE  | Tracking and payment records (safe delete) |
| ALTER   | Added `email` column to Sender & Receiver, `notes` to Parcel |
| MODIFY  | Changed phone width, amount precision, weight precision |
| VIEW    | `parcel_summary_view` — joined view of all tables |
| TRIGGER | `trg_payment_status_update` — auto-updates Parcel on payment |
| SELECT  | JOINs, GROUP BY, aggregate functions, view queries |

---

## 🖥️ Application Features

- **Dashboard** — Live record counts from all 6 tables
- **Sender Module** — Add / Edit / Delete / View senders
- **Receiver Module** — Add / Edit / Delete / View receivers
- **Parcel Module** — Create parcels with type/status dropdowns
- **Route Module** — Manage delivery routes with transport modes
- **Tracking Module** — Log parcel location at each checkpoint
- **Payment Module** — Record payments; triggers DB auto-update
