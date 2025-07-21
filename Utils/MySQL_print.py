import mysql.connector

def test_print_all_countries():
    connection = mysql.connector.connect(
        host='localhost',
        port=3306,
        user='root',
        password='Qwerty123',  # заміни на свій пароль
        database='world'
    )

    cursor = connection.cursor()
    cursor.execute('SELECT * FROM countrylanguage')  # Вибираємо всі поля і всі рядки

    rows = cursor.fetchall()

    for row in rows:
        print(row)

    cursor.close()
    connection.close()