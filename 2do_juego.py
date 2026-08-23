def juego_medio2():
    import random
    import time
    lista = ["+", "-", "*"]

    print("Bienvenido al juego de operaciones matematicas")
    print("preparate para resolever 10 opreaciones matematicas los mas rapido posible")

    tiempo_de_inicio = time.time()
    i = 0

    while i < 10:
        numero1 = random.randint(100, 999)
        numero2 = random.randint(100, 999)
        operacion = random.choice(lista)
        if operacion == "*":
            numero1 = random.randint(10, 99)
            numero2 = random.randint(10, 99)


        try:
            if operacion == "+":
                while True:
                    resultado = numero1 + numero2
                    respuesta = int(input(f"cuento es {numero1} + {numero2}: "))
                    if respuesta == resultado:
                        print("Correcto")
                        i += 1
                        break
                    else:
                        print("Incorrectro, intenta de nuevo")

            if operacion == "-":
                while True:
                    if numero1 >= numero2:
                        resultado = numero1 - numero2
                        respuesta = int(input(f"cuento es {numero1} - {numero2}: "))
                        if respuesta == resultado:
                            print("Correjcto")
                            i += 1
                            break
                        else:
                            print("Incorrecto, intenta de nuevo")
                    else:
                        resultado = numero2 - numero1
                        respuesta = int(input(f"cuento es {numero2} - {numero1}: "))
                        if respuesta == resultado:
                            print("Correcto")
                            i += 1
                            break
                        else:
                            print("Incorrecto, intenta de nuevo")

            if operacion == "*":
                while True:
                    resultado = numero1 * numero2
                    respuesta = int(input(f"cuento es {numero1} * {numero2}: "))
                    if respuesta == resultado:
                        print("Correcto")
                        i += 1
                        break
                    else:
                        print("Incorrecto, intenta de nuevo")

        except ValueError:
            print("Por favor, introduce un numero valido.")
            

    tiempo_fin = time.time()
    tiempo_total = tiempo_fin - tiempo_de_inicio
    print(f"Tiempo total: {tiempo_total} segundos")

juego_medio2()

print("Gato nuevo")

print("Cambio nuev000000oooooo")