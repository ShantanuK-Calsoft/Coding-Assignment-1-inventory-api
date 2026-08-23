CREATE DATABASE inventory_db;
USE inventory_db;

CREATE TABLE Inventory (
    id INT PRIMARY KEY AUTO_INCREMENT,
    purchase_dt DATE NOT NULL,
    cost DECIMAL(10, 2) NOT NULL
);

CREATE TABLE InventoryDetails (
    id INT PRIMARY KEY AUTO_INCREMENT,
    inventory_id INT NOT NULL,
    inventory_details VARCHAR(255),

    FOREIGN KEY (inventory_id)
        REFERENCES Inventory(id)
);

INSERT INTO Inventory (purchase_dt, cost)
VALUES
('2026-01-15', 50000),
('2026-05-20', 75000),
('2026-08-10', 90000),
('2025-12-05', 45000);

INSERT INTO InventoryDetails (inventory_id, inventory_details)
VALUES
(1, 'Laptop Inventory'),
(2, 'Server Inventory'),
(3, 'Networking Equipment'),
(4, 'Desktop Inventory');

SELECT * FROM InventoryDetails;

SELECT
    i.id,
    i.purchase_dt,
    i.cost,
    d.inventory_details
FROM Inventory i
INNER JOIN InventoryDetails d
    ON i.id = d.inventory_id
WHERE i.purchase_dt BETWEEN '2026-01-01' AND '2026-06-30'
ORDER BY i.purchase_dt;