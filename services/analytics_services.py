from database.db import get_connection


def get_dashboard_metrics():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute("SELECT COUNT(*) AS count FROM vehicles")
    total_vehicles = cursor.fetchone()["count"]
    cursor.execute("SELECT COUNT(*) AS count FROM vehicles WHERE status = 'Available'")
    available_vehicles = cursor.fetchone()["count"]

    cursor.execute("SELECT COUNT(*) AS count FROM vehicles WHERE status = 'On Trip'")
    on_trip_vehicles = cursor.fetchone()["count"]

    cursor.execute("SELECT COUNT(*) AS count FROM vehicles WHERE status = 'In Shop'")
    in_shop_vehicles = cursor.fetchone()["count"]

    cursor.execute("SELECT COUNT(*) AS count FROM trips WHERE status = 'Completed'")
    completed_trips = cursor.fetchone()["count"]

    cursor.execute("SELECT COUNT(*) AS count FROM trips WHERE status = 'Dispatched'")
    active_trips = cursor.fetchone()["count"]

    cursor.close()
    connection.close()

    return {
        "total_vehicles": total_vehicles,
        "available_vehicles": available_vehicles,
        "on_trip_vehicles": on_trip_vehicles,
        "in_shop_vehicles": in_shop_vehicles,
        "completed_trips": completed_trips,
        "active_trips": active_trips
    }

def get_vehicle_analytics():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""SELECT v.vehicle_id,v.reg_no,v.vname,v.acq_cost,
            COALESCE(SUM(DISTINCT t.revenue), 0) AS total_revenue,
            COALESCE((SELECT SUM(f.fuel_cost) FROM fuel_logs f WHERE f.vehicle_id = v.vehicle_id), 0) AS fuel_cost,
            COALESCE((SELECT SUM(m.maintenance_cost) FROM maintenance_logs m WHERE m.vehicle_id = v.vehicle_id), 0) AS maintenance_cost,
            COALESCE((SELECT SUM(e.amount) FROM expenses e WHERE e.vehicle_id = v.vehicle_id), 0) AS other_expenses,
            COALESCE((SELECT SUM(t2.end_odometer - t2.start_odometer) FROM trips t2
                WHERE t2.vehicle_id = v.vehicle_id
                AND t2.status = 'Completed'), 0) AS total_distance,
            COALESCE((SELECT SUM(f2.fuel_quantity) FROM fuel_logs f2 WHERE f2.vehicle_id = v.vehicle_id), 0) AS total_fuel
        FROM vehicles v LEFT JOIN trips t ON v.vehicle_id = t.vehicle_id AND t.status = 'Completed'
        GROUP BY v.vehicle_id,v.reg_no,v.vname,v.acq_cost""")

    data = cursor.fetchall()

    cursor.close()
    connection.close()

    for vehicle in data:
        fuel = float(vehicle["total_fuel"])
        distance = float(vehicle["total_distance"])
        revenue = float(vehicle["total_revenue"])
        fuel_cost = float(vehicle["fuel_cost"])
        maintenance_cost = float(vehicle["maintenance_cost"])
        other_expenses = float(vehicle["other_expenses"])
        acquisition_cost = float(vehicle["acq_cost"])

        vehicle["fuel_efficiency"] = (distance / fuel if fuel > 0 else 0)
        vehicle["operational_cost"] = (fuel_cost + maintenance_cost + other_expenses)
        vehicle["roi"] = (((revenue - vehicle["operational_cost"]) / acquisition_cost) * 100 if acquisition_cost > 0 else 0)
    return data