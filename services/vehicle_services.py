from database.db import get_connection

def add_vehicle(reg_no, vname, v_type, max_cap, odometer, acq_cost):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("INSERT INTO vehicles (reg_no, vname, v_type, max_cap, odometer, acq_cost) VALUES (%s, %s, %s, %s, %s, %s)",
                   (reg_no, vname, v_type, max_cap, odometer, acq_cost))
    connection.commit()
    cursor.close()
    connection.close()

def get_vehicles():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute("SELECT * FROM vehicles")
    vehicles = cursor.fetchall()
    cursor.close()
    connection.close()
    return vehicles

def update_vehicle(vehicle_id, reg_no, vname, v_type, max_cap, odometer, acq_cost, status):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("UPDATE vehicles SET reg_no = %s, vname = %s, v_type = %s, max_cap = %s,odometer = %s, acq_cost = %s,status = %s WHERE vehicle_id = %s",
                   (reg_no, vname, v_type, max_cap, odometer, acq_cost, status, vehicle_id))
    connection.commit()
    cursor.close()
    connection.close()

def delete_vehicle(vehicle_id):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("DELETE FROM vehicles WHERE vehicle_id = %s",(vehicle_id,))
    connection.commit()
    cursor.close()
    connection.close()

    