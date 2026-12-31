from database import get_connection

try:
    connection = get_connection()
    print("CivicPulse AI connected to Oracle successfully!")
    connection.close()

except Exception as e:
    print("Connection failed:", e)