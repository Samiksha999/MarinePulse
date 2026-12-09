
-- 1. Total equipment records
SELECT COUNT(*) AS total_equipment
FROM equipment;

-- 2. Equipment by operational status
SELECT status, COUNT(*) AS equipment_count
FROM equipment
GROUP BY status
ORDER BY equipment_count DESC;

-- 3. Equipment by location
SELECT location, COUNT(*) AS total_equipment
FROM equipment
GROUP BY location
ORDER BY total_equipment DESC;

-- 4. Equipment with highest failure counts
SELECT equipment_id, equipment_name, failure_count
FROM equipment
ORDER BY failure_count DESC
LIMIT 5;

-- 5. Total energy consumption by equipment type
SELECT equipment_type,
       SUM(energy_consumption_kwh) AS total_energy
FROM equipment
GROUP BY equipment_type
ORDER BY total_energy DESC;

-- 6. Maintenance equipment
SELECT equipment_id, equipment_name, location,
       failure_count, status
FROM equipment
WHERE status = 'Maintenance';

-- 7. Average operating hours
SELECT ROUND(AVG(operating_hours), 2) AS average_operating_hours
FROM equipment;
