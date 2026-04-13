CREATE DATABASE seismic_project;
USE seismic_project;
SELECT DATABASE();

SELECT COUNT(*) FROM earthquakes;

SELECT MIN(time), MAX(time) FROM earthquakes;

SELECT month, COUNT(*) 
FROM earthquakes 
GROUP BY month
ORDER BY month;

