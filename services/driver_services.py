from database.db import get_connection


def add_driver(dname, lic_no, lic_category, lic_expiry, mobile_no, safety_score):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""INSERT INTO drivers
        (dname, lic_no, lic_category, lic_expiry, mobile_no, safety_score)
        VALUES (%s, %s, %s, %s, %s, %s)
        """,(dname, lic_no, lic_category, lic_expiry, mobile_no, safety_score)
    )

    connection.commit()
    cursor.close()
    connection.close()


def get_drivers():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute("SELECT * FROM drivers")
    drivers = cursor.fetchall()
    cursor.close()
    connection.close()
    return drivers