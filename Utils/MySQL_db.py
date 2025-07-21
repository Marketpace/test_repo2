import mysql.connector

# Параметри підключення
connection = mysql.connector.connect(
    host='localhost',
    port=3306,
    user='root',
    password='Qwerty123',  # заміни на свій пароль
    database='world'
)

cursor = connection.cursor()

cursor.execute('SELECT Name, Population FROM Country WHERE Population > 100000000')

rows = cursor.fetchall()
for row in rows:
    print(row)

cursor.close()
connection.close()



