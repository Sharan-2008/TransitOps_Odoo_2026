import os

import mysql.connector
from dotenv import load_dotenv

load_dotenv()


#database creation if db does not exist
def create_database():
    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )
    cursor = connection.cursor()
    cursor.execute(f"CREATE DATABASE IF NOT EXISTS {os.getenv('DB_NAME')}")
    connection.commit()
    cursor.close()
    connection.close()



def get_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
        )

#creating Tables
def create_tables():
    connection = get_connection()
    cursor = connection.cursor()

#creating vehicles table
    cursor.execute("""CREATE TABLE IF NOT EXISTS vehicles 
            (vehicle_id INT AUTO_INCREMENT PRIMARY KEY,
            reg_no VARCHAR(50) NOT NULL UNIQUE,
            vname VARCHAR(100) NOT NULL,
            v_type VARCHAR(50) NOT NULL,
            max_cap DECIMAL(10,2) NOT NULL,
            odometer DECIMAL(12,2) DEFAULT 0,
            acq_cost DECIMAL(12,2) NOT NULL,
            status ENUM(
                'Available',
                'On Trip',
                'In Shop',
                'Retired'
            ) DEFAULT 'Available'
        )
    """)

#creating users table
    cursor.execute("""CREATE TABLE IF NOT EXISTS users 
                   (user_id INT AUTO_INCREMENT PRIMARY KEY,
                   username VARCHAR(100) NOT NULL,
                   user_email VARCHAR(150) NOT NULL UNIQUE,
                   password VARCHAR(255) NOT NULL,
                   role ENUM('Fleet Manager', 
                   'Driver',
                   'Financial Analyst') NOT NULL)
                   """)
    
#creating trips table
    cursor.execute("""CREATE TABLE IF NOT EXISTS trips
                   (trip_id INT AUTO_INCREMENT PRIMARY KEY,
                   source VARCHAR(255) NOT NULL,
                   destination VARCHAR(255) NOT NULL,
                   vehicle_id INT NOT NULL,
                   driver_id INT NOT NULL,
                   cargo_weight DECIMAL(10,2) NOT NULL,
                   distance DECIMAL(10,2) NOT NULL,
                   start_odometer DECIMAL(12,2) NOT NULL,
                   end_odometer DECIMAL(12,2) NOT NULL,
                   revenue DECIMAL(12,2) NOT NULL DEFAULT 0,
                   status ENUM('Draft',
                   'Dispatched',
                   'Completed',
                   'Cancelled') DEFAULT 'Draft',
                   created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                   FOREIGN KEY (vehicle_id) REFERENCES vehicles(vehicle_id),
                   FOREIGN KEY (driver_id) REFERENCES drivers(driver_id))
                   """)
    
#creating drivers table
    cursor.execute("""CREATE TABLE IF NOT EXISTS drivers
                   (driver_id INT AUTO_INCREMENT PRIMARY KEY,
                   dname VARCHAR(100) NOT NULL,
                   lic_no VARCHAR(50) NOT NULL UNIQUE,
                   lic_expiry DATE NOT NULL,
                   mobile_no VARCHAR(15) NOT NULL,
                   safety_score DECIMAL(5,2) DEFAULT 100,
                   status ENUM('Available',
                    'On Trip',
                    'Off Duty',
                    'Suspended') DEFAULT 'Available')
                   """)

#creating fuel_logs table
    cursor.execute("""CREATE TABLE IF NOT EXISTS fuel_logs
                   (fuel_log_id INT AUTO_INCREMENT PRIMARY KEY,
                   vehicle_id INT NOT NULL,
                   trip_id INT NOT NULL,
                   fuel_date DATE NOT NULL,
                   fuel_quantity DECIMAL(10,2) NOT NULL,
                   fuel_cost DECIMAL(12,2) NOT NULL,
                   FOREIGN KEY (vehicle_id) REFERENCES vehicles(vehicle_id),
                   FOREIGN KEY (trip_id) REFERENCES trips(trip_id))
                   """)
    
#creating maintenance_logs table
    cursor.execute("""CREATE TABLE IF NOT EXISTS maintenance_logs
                   (maintenance_log_id INT AUTO_INCREMENT PRIMARY KEY,
                   vehicle_id INT NOT NULL,
                   maintenance_type VARCHAR(100) NOT NULL,
                   description TEXT,
                   maintenance_cost DECIMAL(12,2) NOT NULL DEFAULT 0,
                   start_date DATE NOT NULL,
                   end_date DATE,
                   status ENUM('Active','Completed') DEFAULT 'Active',
                   FOREIGN KEY (vehicle_id) REFERENCES vehicles(vehicle_id))
                   """)

#creating expenses table
    cursor.execute("""CREATE TABLE IF NOT EXISTS expenses
                   (expense_id INT AUTO_INCREMENT PRIMARY KEY,
                   trip_id INT NOT NULL,
                   vehicle_id INT NOT NULL,
                   expense_type VARCHAR(100) NOT NULL,
                   amount DECIMAL(12,2) NOT NULL,
                   expense_date DATE NOT NULL,
                   description TEXT,
                   FOREIGN KEY (trip_id) REFERENCES trips(trip_id),
                   FOREIGN KEY (vehicle_id) REFERENCES vehicles(vehicle_id))
                   """)

    connection.commit()
    cursor.close()
    connection.close()
