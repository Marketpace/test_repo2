
import mysql.connector

def test_ukraine_exists():
    connection = mysql.connector.connect(
        host='localhost',
        port=3306,
        user='root',
        password='Qwerty123',  # заміни на свій пароль
        database='world'
    )

    cursor = connection.cursor()
    cursor.execute('SELECT Name FROM Country WHERE Name = "Ukraine"')
    result = cursor.fetchone()

    cursor.close()
    connection.close()

    assert result is not None, "❌ Ukraine not found in database!"
    print("✅ Ukraine is present in the database.")



