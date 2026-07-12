from database.db import get_connection


def get_available_vehicles():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute("SELECT * FROM vehicles WHERE status = 'Available'")
    vehicles = cursor.fetchall()
    cursor.close()
    connection.close()
    return vehicles


def get_available_drivers():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute("""SELECT * FROM drivers WHERE status = 'Available' AND lic_expiry >= CURDATE()""")
    drivers = cursor.fetchall()
    cursor.close()
    connection.close()
    return drivers

def create_trip(source, destination, vehicle_id, driver_id,cargo_weight, distance, revenue):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute("SELECT odometer FROM vehicles WHERE vehicle_id = %s",(vehicle_id,))
    vehicle = cursor.fetchone()
    current_odometer = vehicle["odometer"]
    cursor.execute("""INSERT INTO trips
        (source, destination, vehicle_id, driver_id,cargo_weight, distance, start_odometer, end_odometer, revenue)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)""",
        (source,destination,vehicle_id,driver_id,cargo_weight,distance,current_odometer,current_odometer,revenue)
    )
    connection.commit()
    cursor.close()
    connection.close()


def get_trips():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute("""SELECT t.*,v.reg_no,v.vname,d.dname FROM trips t
        JOIN vehicles v ON t.vehicle_id = v.vehicle_id
        JOIN drivers d ON t.driver_id = d.driver_id
        ORDER BY t.trip_id DESC""")
    trips = cursor.fetchall()
    cursor.close()
    connection.close()
    return trips

def dispatch_trip(trip_id):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute("SELECT vehicle_id, driver_id FROM trips WHERE trip_id = %s AND status = 'Draft'",(trip_id,))
    trip = cursor.fetchone()

    if not trip:
        cursor.close()
        connection.close()
        return False

    cursor.execute("UPDATE trips SET status = 'Dispatched' WHERE trip_id = %s",(trip_id,))
    cursor.execute("UPDATE vehicles SET status = 'On Trip' WHERE vehicle_id = %s",(trip["vehicle_id"],))
    cursor.execute("UPDATE drivers SET status = 'On Trip' WHERE driver_id = %s",(trip["driver_id"],))   
    connection.commit()
    cursor.close()
    connection.close()
    return True

def complete_trip(trip_id, end_odometer):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute("""SELECT vehicle_id, driver_id, start_odometer FROM trips WHERE trip_id = %s AND status = 'Dispatched'
        """,(trip_id,))
    
    trip = cursor.fetchone()
    if not trip or end_odometer < trip["start_odometer"]:
        cursor.close()
        connection.close()
        return False

    cursor.execute("""UPDATE trips SET status = 'Completed', end_odometer = %s WHERE trip_id = %s""",
                   (end_odometer, trip_id))
    cursor.execute("""UPDATE vehicles SET status = 'Available', odometer = %s WHERE vehicle_id = %s""",
        (end_odometer, trip["vehicle_id"]))

    cursor.execute("""UPDATE drivers SET status = 'Available' WHERE driver_id = %s""",
        (trip["driver_id"],))
    connection.commit()
    cursor.close()
    connection.close()
    return True