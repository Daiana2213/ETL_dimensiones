import pandas as pd

def transformar_clientes(df):
    df['NombreCliente'] = df['FirstName'] + " " + df['LastName']
    return df[['CustomerID','NombreCliente','Country','City']]

def transformar_productos(df):
    return df[['ProductID','ProductName','Category','Price']]

def transformar_tiempo(df_orders):
    df_orders['Fecha'] = pd.to_datetime(df_orders['OrderDate'])
    df_orders['Dia'] = df_orders['Fecha'].dt.day
    df_orders['Mes'] = df_orders['Fecha'].dt.month
    df_orders['NombreMes'] = df_orders['Fecha'].dt.strftime("%B")
    df_orders['Trimestre'] = df_orders['Fecha'].dt.quarter
    df_orders['Año'] = df_orders['Fecha'].dt.year
    df_orders['DiaSemana'] = df_orders['Fecha'].dt.day_name()
    return df_orders[['Fecha','Dia','Mes','NombreMes','Trimestre','Año','DiaSemana']]
