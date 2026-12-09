
CREATE TABLE IF NOT EXISTS equipment (
    equipment_id VARCHAR(20) PRIMARY KEY,
    equipment_name VARCHAR(100) NOT NULL,
    equipment_type VARCHAR(50),
    location VARCHAR(50),
    installation_date DATE,
    last_maintenance_date DATE,
    operating_hours NUMERIC(12,2),
    failure_count INTEGER,
    energy_consumption_kwh NUMERIC(12,2),
    status VARCHAR(30)
);
