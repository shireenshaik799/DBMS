import pymysql

connection = pymysql.connect(
    host='localhost',
    user='root',
    password='shireen@786',
    database='shir_db',
    port=3306,
    charset='utf8'
)

print("DB connected")

connection.close()

print("DB disconnected")
