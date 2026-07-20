from functions.filtro_teorias import leer_teoria
from database.connection import guardar_entrada
import datetime

fecha = datetime.date.today()

emocion = input("Hola, ¿cómo te sientes hoy?: ")

relato = input("Cúentame, ¿Qué pasó?: ")

teoria = leer_teoria(relato)
teorias_str = ",".join(teoria)

guardar_entrada(fecha, emocion, relato, teorias_str)

print(teoria)
