def juego_medio1():
    lista = ["gato", "perro", "pez", "loro", "cocodrilo", "caballo", "conejo", "tortuga", "serpiente", "raton"]
    import random
    animal = random.choice(lista)

    palabra_acumulada = ""

    i = 0
    intentos = 0
    ronda = 0


    while True:
        letra = input("Escoje una letra:")
        
        if letra == animal[i]:
            palabra_acumulada += letra
            print("Correcto, vas por buen camino")
            i += 1
            
        else:
            print("Incorrecto, intenta de nuevo")
            intentos += 1
        if intentos >= 15:
            print("Lo siento, has perdido. el animal era: ", animal)
            print("Gracias por jugar")
            break
        
            
        if palabra_acumulada == animal:
            print("Felicidades, el animal era: ", animal)
            break  

juego_medio1()

print("Juego modificado")

