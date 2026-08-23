def juego_dificil():

    
    jugador = "J"
    conteo = 0
    distancia = 0

    import random
    tablero = [[10, 0,  1,  2,  3,  4], 
               [0, "", "", "", "", ""], 
               [1, "", "", "", "", ""], 
               [2, "", "", "", "", ""], 
               [3, "", "", "", "", ""],
               [4, "", "", "", "", ""] 
            ]

    fila_aleatoria = random.randint(1, 5)
    columna_aleatoria = random.randint(1, 5)

    posicion_Tesoro = (fila_aleatoria, columna_aleatoria)
    

    while True:

        fila_inicio = random.randint(1, 5)
        columna_inicio = random.randint(1, 5)

        posicion_inicio = (fila_inicio, columna_inicio)

        if posicion_Tesoro != posicion_inicio:
            tablero[fila_inicio][columna_inicio] = jugador
            break

    pasos_minimos = abs(fila_inicio - fila_aleatoria) + abs(columna_inicio - columna_aleatoria)

    print("Bienvenido al juego de busca el tesoro")
    print("Tienes una posicion inicial (J) y tienes que buscar el tesoro en el mapa")
    print("Puedes moverte unicamente por los cuadros que no tienen numeros")
    print("Para moverte tienes 4 opciones: arriba, abajo, izquierda, derecha")
    print("El objetivo es encontrar el tesoro con el menor numero de pasas posibles")
    print("")
    
    while True:

        
        for fila in tablero:
            print(fila)



        
        movimiento = input()
        if movimiento == "arriba":
            tablero[fila_inicio][columna_inicio] = ""
            tablero[(fila_inicio := fila_inicio - 1)][columna_inicio] = "J"
            conteo += 1
            posicion_inicio = (fila_inicio, columna_inicio)

        if movimiento == "abajo":
            tablero[fila_inicio][columna_inicio] = ""
            tablero[(fila_inicio := fila_inicio + 1)][columna_inicio] = "J"
            conteo += 1
            posicion_inicio = (fila_inicio, columna_inicio)

        if movimiento == "derecha":
            tablero[fila_inicio][columna_inicio] = ""
            tablero[fila_inicio][(columna_inicio := columna_inicio + 1)] = "J"
            conteo += 1
            posicion_inicio = (fila_inicio, columna_inicio)

        if movimiento == "izquierda":
            tablero[fila_inicio][columna_inicio] = ""
            tablero[fila_inicio][(columna_inicio := columna_inicio - 1)] = "J"
            conteo += 1
            posicion_inicio = (fila_inicio, columna_inicio)

        if posicion_inicio == posicion_Tesoro:
            for fila in tablero:
                print(fila)
            print("¡¡Fecilidades, hallaste el tesoro!!")
            print(f"Tu numero de intentos es: {conteo}")
            print(f"El numero de intentos minimos necesarios es de {pasos_minimos}")

            break
        


    


juego_dificil()