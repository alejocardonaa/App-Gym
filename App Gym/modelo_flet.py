import sqlite3

class Conexion: 
    def crear_tabla():
        conn = sqlite3.connect("rutinas.db")
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS rutinas_base (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                dia TEXT,
                nombre TEXT,
                series INTEGER,
                repeticiones INTEGER,
                peso REAL
            )
        """)
        conn.commit()
        conn.close()

class BaseDeDatos():
   
    def agregar_ejercicio_base(self, dia, nombre, series, repeticiones, peso):
        conn = sqlite3.connect("rutinas.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO rutinas_base (dia, nombre, series, repeticiones, peso) VALUES (?, ?, ?, ?, ?)",
                       (dia, nombre, series, repeticiones, peso))
        conn.commit()
        conn.close()

    def eliminar_ejercicio_base(self, id_ejercicio):
        conn = sqlite3.connect("rutinas.db")
        cursor = conn.cursor()
        cursor.execute("DELETE FROM rutinas_base WHERE id = ?", (id_ejercicio,))
        conn.commit()
        conn.close()

    def editar_ejercicio_base(self, id_ejercicio, nombre, series, repeticiones, peso):
        conn = sqlite3.connect("rutinas.db")
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE rutinas_base
            SET nombre = ?, series = ?, repeticiones = ?, peso = ?
            WHERE id = ?
        """, (nombre, series, repeticiones, peso, id_ejercicio))
        conn.commit()
        conn.close()

    def obtener_ejercicios_base(self, dia):
        conn = sqlite3.connect("rutinas.db")
        cursor = conn.cursor()
        cursor.execute("SELECT id, nombre, series, repeticiones, peso FROM rutinas_base WHERE dia = ?", (dia,))
        datos = cursor.fetchall()
        conn.close()
        return datos

        