from database.db import get_connection


def authenticate_user(user_email, password):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute("""SELECT user_id, username, user_email, role FROM users WHERE user_email = %s AND password = %s""",
        (user_email, password))
    user = cursor.fetchone()
    cursor.close()
    connection.close()
    return user