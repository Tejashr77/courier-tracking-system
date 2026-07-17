-- ============================================================
-- DBMS MINI PROJECT: COURIER & PARCEL TRACKING SYSTEM
-- Database: courier_tracking_db
-- Backend: MySQL
-- Author: Academic DBMS Project
-- Date: 2026
-- ============================================================

-- Create and use database
DROP DATABASE IF EXISTS courier_tracking_db;
CREATE DATABASE courier_tracking_db
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;
USE courier_tracking_db;

-- ============================================================
-- TABLE 1: SENDER
-- Stores details of the parcel sender
-- ============================================================
CREATE TABLE Sender (
    sender_id   INT AUTO_INCREMENT PRIMARY KEY,
    name        VARCHAR(100) NOT NULL,
    phone       VARCHAR(15)  NOT NULL UNIQUE,
    address     VARCHAR(255) NOT NULL,
    city        VARCHAR(100) NOT NULL,
    pincode     VARCHAR(10)  NOT NULL
);

-- ============================================================
-- TABLE 2: RECEIVER
-- Stores details of the parcel receiver
-- ============================================================
CREATE TABLE Receiver (
    receiver_id INT AUTO_INCREMENT PRIMARY KEY,
    name        VARCHAR(100) NOT NULL,
    phone       VARCHAR(15)  NOT NULL UNIQUE,
    address     VARCHAR(255) NOT NULL,
    city        VARCHAR(100) NOT NULL,
    pincode     VARCHAR(10)  NOT NULL
);

-- ============================================================
-- TABLE 3: PARCEL
-- Stores parcel details with FK to Sender and Receiver
-- ============================================================
CREATE TABLE Parcel (
    parcel_id     INT AUTO_INCREMENT PRIMARY KEY,
    sender_id     INT          NOT NULL,
    receiver_id   INT          NOT NULL,
    weight        DECIMAL(8,2) NOT NULL,          -- in kg
    type          VARCHAR(50)  NOT NULL,           -- e.g. Document, Electronics
    dispatch_date DATE         NOT NULL,
    delivery_date DATE,
    status        VARCHAR(50)  NOT NULL DEFAULT 'Pending',
    CONSTRAINT fk_parcel_sender   FOREIGN KEY (sender_id)   REFERENCES Sender(sender_id)   ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT fk_parcel_receiver FOREIGN KEY (receiver_id) REFERENCES Receiver(receiver_id) ON DELETE CASCADE ON UPDATE CASCADE
);

-- ============================================================
-- TABLE 4: ROUTE
-- Stores route/logistics details
-- ============================================================
CREATE TABLE Route (
    route_id        INT AUTO_INCREMENT PRIMARY KEY,
    source          VARCHAR(100) NOT NULL,
    destination     VARCHAR(100) NOT NULL,
    distance        DECIMAL(10,2) NOT NULL,       -- in km
    estimated_time  VARCHAR(50)  NOT NULL,         -- e.g. "2 days"
    transport_mode  VARCHAR(50)  NOT NULL           -- Road / Rail / Air
);

-- ============================================================
-- TABLE 5: TRACKING
-- Tracks a parcel's journey through routes; FK to Parcel & Route
-- ============================================================
CREATE TABLE Tracking (
    tracking_id       INT AUTO_INCREMENT PRIMARY KEY,
    parcel_id         INT          NOT NULL,
    route_id          INT          NOT NULL,
    current_location  VARCHAR(150) NOT NULL,
    tracking_date     DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP,
    delivery_status   VARCHAR(50)  NOT NULL DEFAULT 'In Transit',
    CONSTRAINT fk_tracking_parcel FOREIGN KEY (parcel_id) REFERENCES Parcel(parcel_id) ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT fk_tracking_route  FOREIGN KEY (route_id)  REFERENCES Route(route_id)   ON DELETE CASCADE ON UPDATE CASCADE
);

-- ============================================================
-- TABLE 6: PAYMENT
-- Stores payment info linked to a Parcel
-- ============================================================
CREATE TABLE Payment (
    payment_id     INT AUTO_INCREMENT PRIMARY KEY,
    parcel_id      INT           NOT NULL,
    amount         DECIMAL(10,2) NOT NULL,
    payment_mode   VARCHAR(50)   NOT NULL,          -- Cash / Card / UPI
    payment_status VARCHAR(50)   NOT NULL DEFAULT 'Pending',
    payment_date   DATE          NOT NULL,
    CONSTRAINT fk_payment_parcel FOREIGN KEY (parcel_id) REFERENCES Parcel(parcel_id) ON DELETE CASCADE ON UPDATE CASCADE
);


-- ============================================================
-- INSERT RECORDS INTO SENDER (min 5)
-- ============================================================
INSERT INTO Sender (name, phone, address, city, pincode) VALUES
('Rajesh Kumar',    '9876543210', '12, MG Road, Near Park',      'Mumbai',   '400001'),
('Priya Sharma',   '9823456781', '45, Gandhi Nagar, Block A',    'Delhi',    '110001'),
('Amit Verma',     '9912345678', '78, Lake View Colony',         'Pune',     '411001'),
('Sunita Patel',   '9834567890', '33, Shivaji Marg, Sector 5',  'Ahmedabad','380001'),
('Vikram Singh',   '9756781234', '101, Rose Garden, Phase 2',    'Jaipur',   '302001'),
('Meena Iyer',     '9645678901', '22, Anna Salai, T.Nagar',      'Chennai',  '600017');

-- ============================================================
-- INSERT RECORDS INTO RECEIVER (min 5)
-- ============================================================
INSERT INTO Receiver (name, phone, address, city, pincode) VALUES
('Ananya Reddy',   '9900112233', '56, Jubilee Hills, Road 10',   'Hyderabad','500033'),
('Rohit Mehta',    '9811234567', '89, Koramangala, 5th Block',   'Bangalore','560034'),
('Kavita Desai',   '9733456789', '14, Civil Lines, Near Court',  'Nagpur',   '440001'),
('Suresh Nair',    '9687654321', '71, Palarivattom, East Side',  'Kochi',    '682025'),
('Deepika Joshi',  '9512345678', '30, Hazratganj, Opp. Park',    'Lucknow',  '226001'),
('Arjun Malhotra', '9623456780', '5, Sector 17, Near Mall',      'Chandigarh','160017');

-- ============================================================
-- INSERT RECORDS INTO PARCEL (min 5)
-- ============================================================
INSERT INTO Parcel (sender_id, receiver_id, weight, type, dispatch_date, delivery_date, status) VALUES
(1, 1, 2.50, 'Electronics',  '2026-05-01', '2026-05-05', 'Delivered'),
(2, 2, 0.80, 'Document',     '2026-05-03', NULL,          'In Transit'),
(3, 3, 5.00, 'Clothing',     '2026-05-05', NULL,          'Dispatched'),
(4, 4, 1.20, 'Gift',         '2026-05-08', '2026-05-11', 'Delivered'),
(5, 5, 3.75, 'Perishable',   '2026-05-10', NULL,          'Pending'),
(6, 6, 0.50, 'Document',     '2026-05-12', NULL,          'In Transit');

-- ============================================================
-- INSERT RECORDS INTO ROUTE (min 5)
-- ============================================================
INSERT INTO Route (source, destination, distance, estimated_time, transport_mode) VALUES
('Mumbai',    'Hyderabad', 711.00,  '2 Days',  'Road'),
('Delhi',     'Bangalore', 2150.00, '3 Days',  'Air'),
('Pune',      'Nagpur',    570.00,  '1 Day',   'Road'),
('Ahmedabad', 'Kochi',     1650.00, '3 Days',  'Rail'),
('Jaipur',    'Lucknow',   530.00,  '2 Days',  'Road'),
('Chennai',   'Chandigarh',2200.00, '4 Days',  'Air');

-- ============================================================
-- INSERT RECORDS INTO TRACKING (min 5)
-- ============================================================
INSERT INTO Tracking (parcel_id, route_id, current_location, tracking_date, delivery_status) VALUES
(1, 1, 'Hyderabad Hub',      '2026-05-05 10:30:00', 'Delivered'),
(2, 2, 'Delhi Sorting Hub',  '2026-05-04 14:00:00', 'In Transit'),
(3, 3, 'Pune Dispatch Hub',  '2026-05-05 09:15:00', 'Dispatched'),
(4, 4, 'Kochi Delivery Hub', '2026-05-11 16:45:00', 'Delivered'),
(5, 5, 'Jaipur Warehouse',   '2026-05-10 11:00:00', 'Pending'),
(6, 6, 'Chennai Airport',    '2026-05-13 08:30:00', 'In Transit');

-- ============================================================
-- INSERT RECORDS INTO PAYMENT (min 5)
-- ============================================================
INSERT INTO Payment (parcel_id, amount, payment_mode, payment_status, payment_date) VALUES
(1, 450.00,  'UPI',   'Paid',    '2026-05-01'),
(2, 120.00,  'Cash',  'Paid',    '2026-05-03'),
(3, 750.00,  'Card',  'Pending', '2026-05-05'),
(4, 300.00,  'UPI',   'Paid',    '2026-05-08'),
(5, 600.00,  'Cash',  'Pending', '2026-05-10'),
(6, 180.00,  'Card',  'Paid',    '2026-05-12');


-- ============================================================
-- UPDATE QUERIES
-- ============================================================

-- Update parcel status to Delivered
UPDATE Parcel SET status = 'Delivered', delivery_date = '2026-05-14'
WHERE parcel_id = 6;

-- Update payment status to Paid
UPDATE Payment SET payment_status = 'Paid'
WHERE payment_id = 3;

-- Update sender phone number
UPDATE Sender SET phone = '9876543999'
WHERE sender_id = 1;

-- Update tracking current location
UPDATE Tracking SET current_location = 'Nagpur Delivery Hub', delivery_status = 'Delivered'
WHERE tracking_id = 3;


-- ============================================================
-- DELETE QUERIES
-- ============================================================

-- Delete a specific tracking record (demo only)
-- DELETE FROM Tracking WHERE tracking_id = 6;

-- Delete a payment record (demo only)
-- DELETE FROM Payment WHERE payment_id = 5;

-- (Commented out to preserve data integrity in the running project)


-- ============================================================
-- ALTER TABLE QUERIES
-- ============================================================

-- Add a new column 'email' to Sender table
ALTER TABLE Sender ADD COLUMN email VARCHAR(150);

-- Add a new column 'email' to Receiver table
ALTER TABLE Receiver ADD COLUMN email VARCHAR(150);

-- Add column 'notes' to Parcel table
ALTER TABLE Parcel ADD COLUMN notes TEXT;

-- ============================================================
-- MODIFY COLUMN QUERIES
-- ============================================================

-- Modify phone column width in Sender
ALTER TABLE Sender MODIFY COLUMN phone VARCHAR(20) NOT NULL;

-- Modify amount precision in Payment
ALTER TABLE Payment MODIFY COLUMN amount DECIMAL(12,2) NOT NULL;

-- Modify weight precision in Parcel
ALTER TABLE Parcel MODIFY COLUMN weight DECIMAL(10,3) NOT NULL;


-- ============================================================
-- VIEW CREATION
-- Shows a comprehensive summary of all parcel info
-- ============================================================
CREATE OR REPLACE VIEW parcel_summary_view AS
SELECT
    p.parcel_id,
    s.name          AS sender_name,
    s.city          AS sender_city,
    r.name          AS receiver_name,
    r.city          AS receiver_city,
    p.weight,
    p.type,
    p.dispatch_date,
    p.delivery_date,
    p.status        AS parcel_status,
    pay.amount,
    pay.payment_mode,
    pay.payment_status,
    t.current_location,
    t.delivery_status
FROM Parcel p
JOIN Sender   s   ON p.sender_id   = s.sender_id
JOIN Receiver r   ON p.receiver_id = r.receiver_id
LEFT JOIN Payment  pay ON p.parcel_id = pay.parcel_id
LEFT JOIN Tracking t   ON p.parcel_id = t.parcel_id;


-- ============================================================
-- TRIGGER CREATION
-- Auto-update Parcel.status when Payment.payment_status = 'Paid'
-- ============================================================
DELIMITER $$

CREATE TRIGGER trg_payment_status_update
AFTER UPDATE ON Payment
FOR EACH ROW
BEGIN
    -- When payment is marked Paid, mark parcel as Ready to Dispatch
    IF NEW.payment_status = 'Paid' AND OLD.payment_status != 'Paid' THEN
        UPDATE Parcel
        SET status = 'Ready to Dispatch'
        WHERE parcel_id = NEW.parcel_id
          AND status = 'Pending';
    END IF;
END$$

DELIMITER ;

-- Trigger 2: Log tracking entry automatically on new parcel insert (after first route assigned)
DELIMITER $$

CREATE TRIGGER trg_log_dispatch
AFTER INSERT ON Parcel
FOR EACH ROW
BEGIN
    -- Insert a default tracking record for each new parcel
    -- Route 1 is used as a placeholder; the user updates this from frontend
    INSERT INTO Tracking (parcel_id, route_id, current_location, tracking_date, delivery_status)
    VALUES (NEW.parcel_id, 1, 'Origin Warehouse', NOW(), 'Processing');
END$$

DELIMITER ;


-- ============================================================
-- SAMPLE SELECT QUERIES
-- ============================================================

-- Select all parcels with sender and receiver info
SELECT p.parcel_id, s.name AS sender, r.name AS receiver, p.status
FROM Parcel p
JOIN Sender s   ON p.sender_id   = s.sender_id
JOIN Receiver r ON p.receiver_id = r.receiver_id;

-- Select all delivered parcels
SELECT * FROM Parcel WHERE status = 'Delivered';

-- Select from view
SELECT * FROM parcel_summary_view;

-- Count parcels by status
SELECT status, COUNT(*) AS count FROM Parcel GROUP BY status;

-- Highest payment amount
SELECT MAX(amount) AS max_payment FROM Payment;
