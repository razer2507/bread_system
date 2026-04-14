import sqlite3
import time
import os


def conectardb():
    conexion = sqlite3.connect('gluten.db')
    cursor = conexion.cursor()
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS productos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    costo REAL NOT NULL CHECK(costo >= 0),
    pvp REAL NOT NULL CHECK(pvp >= 0);
    '''
    )
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS clientes(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    primera_compra TEXT
    );
    '''
    )
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS ventas(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    id_cliente INTEGER,
    id_prod INTEGER,
    cantidad INTEGER CHECK(cantidad > 0),
    total REAL,
    estado INTEGER,
    FOREIGN KEY(id_cliente) REFERENCES clientes(id) ON DELETE CASCADE,
    FOREIGN KEY(id_prod) REFERENCES productos(id) ON DELETE CASCADE
    );
    '''
    )
    return conexion

def insertar_datos(conexion,tabla:int):
    cursor = conexion.cursor
    match tabla:
        case 1:
            




while 1:
    conexion_db = conectardb()
    cursor = conexion_db.cursor()
