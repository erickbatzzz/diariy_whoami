# Descripción-----------------------------------------------------------
# Script de conexión mediante sqlite para guardar los datos de cada
# entrada en la aplicación

import sqlite3

def guardar_entrada(fecha, emocion, relato, teorias):
	
	#conectarse con el archivo de la base de datos
	
	conexion=sqlite3.connect("data/diary.db")
	
    # cursor para ejecutar acciones
	
	cursor=conexion.cursor()
	
	cursor.execute("""CREATE TABLE IF NOT EXISTS registros
    (
			ID INTEGER PRIMARY KEY AUTOINCREMENT,
			fecha DATE,
			emocion TEXT,
			relato TEXT,
			teorias TEXT
		);
		""")
	cursor.execute("""
		INSERT INTO registros
		(fecha, emocion, relato, teorias)
		VALUES (?,?,?,?)
		""",
		(fecha, emocion, relato, teorias)
		)
	
	# guardamos los cambios de la conexión 
	conexion.commit()
	
	# cierre de conexión
	conexion.close()	
				  
