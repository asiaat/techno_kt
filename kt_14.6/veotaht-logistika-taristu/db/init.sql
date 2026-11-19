-- OÜ VeoTäht Logistika algandmed (PostgreSQL)
CREATE TABLE IF NOT EXISTS vehicles (
    truck_id VARCHAR(20) PRIMARY KEY,
    driver_name VARCHAR(100) NOT NULL,
    vehicle_type VARCHAR(50) NOT NULL,
    status VARCHAR(30) DEFAULT 'TEEL'
);

CREATE TABLE IF NOT EXISTS shipments (
    order_id VARCHAR(30) PRIMARY KEY,
    client_name VARCHAR(100) NOT NULL,
    origin VARCHAR(80) NOT NULL,
    destination VARCHAR(80) NOT NULL,
    assigned_truck VARCHAR(20) REFERENCES vehicles(truck_id),
    status VARCHAR(30) DEFAULT 'PLANEERITUD'
);

INSERT INTO vehicles (truck_id, driver_name, vehicle_type, status) VALUES
    ('EE-999-VEO', 'Jaanus Rebane', 'Külmikveok (Scania R500)', 'TEEL'),
    ('EE-450-VEO', 'Toomas Kask', 'Tenthaagis (Volvo FH)', 'LAADIMISEL'),
    ('EE-112-VEO', 'Margus Tamm', 'Kaubik (MB Sprinter)', 'TERMINALIS')
ON CONFLICT DO NOTHING;

INSERT INTO shipments (order_id, client_name, origin, destination, assigned_truck, status) VALUES
    ('ECMR-2026-101', 'Baltic ColdChain OÜ', 'Tallinn', 'Helsingi', 'EE-999-VEO', 'TEEL'),
    ('ECMR-2026-102', 'Nordic Timber AB', 'Tartu', 'Stockholm', 'EE-450-VEO', 'LAADIMISEL'),
    ('ECMR-2026-103', 'Põhja Kaubandus AS', 'Pärnu', 'Riia', 'EE-112-VEO', 'OOTEL')
ON CONFLICT DO NOTHING;
