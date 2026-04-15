import pyodbc

class SqlLoader:
    def __init__(self, connection_string):
        self.connection_string = connection_string

    def insert_dim_cliente(self, df):
        conn = pyodbc.connect(self.connection_string)
        cursor = conn.cursor()
        for _, row in df.iterrows():
            cursor.execute("""
                IF NOT EXISTS (SELECT 1 FROM DimCliente WHERE IdCliente = ?)
                INSERT INTO DimCliente (IdCliente, NombreCliente, Pais, Region, Ciudad)
                VALUES (?, ?, ?, ?, ?)
            """, row['CustomerID'], row['CustomerID'], row['NombreCliente'], row['Country'], None, row['City'])
        conn.commit()
        conn.close()

    def insert_dim_producto(self, df):
        conn = pyodbc.connect(self.connection_string)
        cursor = conn.cursor()
        for _, row in df.iterrows():
            cursor.execute("""
                IF NOT EXISTS (SELECT 1 FROM DimProducto WHERE IdProducto = ?)
                INSERT INTO DimProducto (IdProducto, NombreProducto, Categoria, PrecioUnitario, Proveedor)
                VALUES (?, ?, ?, ?, ?)
            """, row['ProductID'], row['ProductID'], row['ProductName'], row['Category'], row['Price'], "N/A")
        conn.commit()
        conn.close()

    def insert_dim_tiempo(self, df):
        conn = pyodbc.connect(self.connection_string)
        cursor = conn.cursor()
        for _, row in df.iterrows():
            cursor.execute("""
                IF NOT EXISTS (SELECT 1 FROM DimTiempo WHERE Fecha = ?)
                INSERT INTO DimTiempo (Fecha, Dia, Mes, NombreMes, Trimestre, Año, DiaSemana)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, row['Fecha'], row['Fecha'], row['Dia'], row['Mes'], row['NombreMes'], row['Trimestre'], row['Año'], row['DiaSemana'])
        conn.commit()
        conn.close()
