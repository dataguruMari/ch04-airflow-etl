# Airflow Project – Automated ETL (Daily Temperature Tracker)

## Overview
This project demonstrates how to automate an ETL pipeline using **Apache Airflow**.  
It extracts daily weather data from the OpenWeather API, transforms it, and loads it into PostgreSQL automatically.

---

## Workflow
1. **Extract** → Pull live weather data from API  
2. **Transform** → Add temperature in Fahrenheit  
3. **Load** → Append to PostgreSQL table `daily_weather`

---

## Setup
1. Create a PostgreSQL database:
   ```sql
   CREATE DATABASE weather_db;
