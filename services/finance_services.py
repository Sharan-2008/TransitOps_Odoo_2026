from database.db import get_connection


def add_fuel_log(vehicle_id, trip_id, fuel_date, fuel_quantity, fuel_cost):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""INSERT INTO fuel_logs(vehicle_id, trip_id, fuel_date, fuel_quantity, fuel_cost)
        VALUES (%s, %s, %s, %s, %s)""",
        (vehicle_id, trip_id, fuel_date, fuel_quantity, fuel_cost))
    connection.commit()
    cursor.close()
    connection.close()


def get_fuel_logs():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute("""SELECT f.*, v.reg_no FROM fuel_logs f
        JOIN vehicles v ON f.vehicle_id = v.vehicle_id
        ORDER BY f.fuel_log_id DESC
        """)
    logs = cursor.fetchall()
    cursor.close()
    connection.close()
    return logs


def add_expense(trip_id, vehicle_id, expense_type,amount, expense_date, description):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""INSERT INTO expenses(trip_id, vehicle_id, expense_type,amount, expense_date, description)
        VALUES (%s, %s, %s, %s, %s, %s)""",
        (trip_id,vehicle_id,expense_type,amount,expense_date,description))
    connection.commit()
    cursor.close()
    connection.close()


def get_expenses():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute("""SELECT e.*, v.reg_no FROM expenses e
        JOIN vehicles v ON e.vehicle_id = v.vehicle_id
        ORDER BY e.expense_id DESC
        """)
    expenses = cursor.fetchall()
    cursor.close()
    connection.close()
    return expenses