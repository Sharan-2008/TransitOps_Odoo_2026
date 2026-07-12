from database.db import get_connection


def add_maintenance(vehicle_id,maintenance_type,description,maintenance_cost,start_date):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""INSERT INTO maintenance_logs(vehicle_id, maintenance_type, description,maintenance_cost, start_date)
        VALUES (%s, %s, %s, %s, %s)""",
        (vehicle_id,maintenance_type,description,maintenance_cost,start_date))
    cursor.execute("""UPDATE vehicles SET status = 'In Shop' WHERE vehicle_id = %s""",(vehicle_id,))
    connection.commit()
    cursor.close()
    connection.close()


def get_maintenance_logs():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute("""SELECT m.*,v.reg_no,v.vname FROM maintenance_logs m
        JOIN vehicles v
        ON m.vehicle_id = v.vehicle_id
        ORDER BY m.maintenance_log_id DESC""")

    logs = cursor.fetchall()

    cursor.close()
    connection.close()
    return logs


def complete_maintenance(maintenance_log_id, end_date):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute("""SELECT vehicle_id FROM maintenance_logs WHERE maintenance_log_id = %s AND status = 'Active'""",
        (maintenance_log_id,))

    log = cursor.fetchone()

    if not log:
        cursor.close()
        connection.close()
        return False

    cursor.execute("""UPDATE maintenance_logs SET status = 'Completed',end_date = %s WHERE maintenance_log_id = %s""",
        (end_date, maintenance_log_id))

    cursor.execute("""UPDATE vehicles SET status = 'Available' WHERE vehicle_id = %s""",
        (log["vehicle_id"],))
    connection.commit()
    cursor.close()
    connection.close()
    return True