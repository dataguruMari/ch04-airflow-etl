CREATE TABLE IF NOT EXISTS daily_weather (
    city VARCHAR(50),
    temp FLOAT,
    humidity INT,
    description VARCHAR(100),
    temp_fahrenheit FLOAT,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
