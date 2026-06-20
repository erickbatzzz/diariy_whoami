# leer_teoria() función encargada de leer hacer la equivalencia de la teoria 
# y el contenido puesto por el usuario

diccionario={
    "trabajo":"Marx",
    "jefe":"Marx",
    "verguenza":"Elías",
    "aislado":"Durkheim",
    "apariencia":"Goffman",
    "disciplina":"Weber",
    "rutina":"Goffman",
    "hipocresia":"Goffman",
    "amor":"Bauman"
}



def leer_teoria(texto):

    texto = texto.lower()

    teorias_detectadas=set()

    for palabra, teoria in diccionario.items():

        if palabra in texto:
            teorias_detectadas.add(teoria)
    return list(teorias_detectadas)
