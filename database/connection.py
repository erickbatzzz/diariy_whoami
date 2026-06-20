# Descripción-----------------------------------------------------------
# Script de conexión mediante sqlite para guardar los datos de cada
# entrada en la aplicación

import sqlite3

# conexión con el archivo de base de datos

conect = sqlite3.connect("data/diary.db")

# Creamos un cursor para ejecutar acciones 

cursor = conect.cursor()

# Creamos nuestra tabla y grabamos el registro

cursor.execute("""CREATE TABLE IF NOT EXISTS registros
							(ID INTEGER PRIMARY KEY AUTOINCREMENT,
							 fecha DATE,
							 emocion TEXT,
							 relato TEXT,
							 teorias TEXT);""")

cursor.execute("""INSERT INTO registros (fecha, emocion, relato, teorias) 
				  VALUES ('2026-06-19', 
						  'frustrado', 
						  'no aguanto la hipocresia de mis compañeros de trabajo', 
						  'Marx,Goffman')""")

# Confirmación de los cambios

conect.commit()

# Cerramos la conexión al final

conect.close()
