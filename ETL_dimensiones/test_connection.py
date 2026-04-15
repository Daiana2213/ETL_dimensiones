import pyodbc

connection_string = "DRIVER={ODBC Driver 17 for SQL Server};SERVER=DAIANA-LT\\SQLEXPRESS;DATABASE=VentasDW;Trusted_Connection=yes;"

try:
    conn = pyodbc.connect(connection_string)
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM DimCliente;")
    result = cursor.fetchone()
    print("Conexión exitosa. Total clientes en DimCliente:", result[0])
    conn.close()
except Exception as e:
    print("Error de conexión:", e)
