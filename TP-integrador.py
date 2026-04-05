print("TP integrador – Repetitivas- Condicionales y Secuenciales.")
print("Ejercicio 1: EL KIOSCO")

done = True

while done:
    nombre_cliente = input("Por favor, ingrese el nombre del cliente: ")
    if not nombre_cliente.isalpha():
        print("Error: El nombre debe contener solo letras. Intente nuevamente.")
        continue

    cantidad_productos = input("Por favor, ingrese la cantidad de productos a comprar: ")
    if not cantidad_productos.isdigit() or int(cantidad_productos) <= 0:
        print("Error: La cantidad de productos debe ser un número entero positivo. Intente nuevamente.")
        continue

    cantidad_productos = int(cantidad_productos)
    total_sin_descuentos = 0
    total_con_descuentos = 0

    for i in range(1, cantidad_productos + 1):
        precio_producto = input(f"Producto {i} - Precio: ")
        if not precio_producto.isdigit():
            print("Error: El precio debe ser un número entero. Intente nuevamente.")
            continue

        precio_producto = int(precio_producto)
        total_sin_descuentos += precio_producto

        descuento = input(f"Producto {i} - Descuento (S/N): ").lower()
        while descuento not in ['s', 'n']:
            print("Error: Debe ingresar 'S' para sí o 'N' para no. Intente nuevamente.")
            descuento = input(f"Producto {i} - Descuento (S/N): ").lower()

        if descuento == 's':
            precio_con_descuento = precio_producto * 0.9
            total_con_descuentos += precio_con_descuento
        else:
            total_con_descuentos += precio_producto

    ahorro_total = total_sin_descuentos - total_con_descuentos
    promedio_por_producto = total_con_descuentos / cantidad_productos

    print(f"Total sin descuentos: ${total_sin_descuentos}")
    print(f"Total con descuentos: ${total_con_descuentos:.2f}")
    print(f"Ahorro: ${ahorro_total:.2f}")
    print(f"Promedio por producto: ${promedio_por_producto:.2f}")

    done = False

print("Ejercicio 2: ACCESO AL CAMPUS Y MENÚ SEGURO")

usuario_correcto = "alumno"
clave_correcta = "python123"
intentos = 0
max_intentos = 3

while intentos < max_intentos:
    usuario_ingresado = input(f"Intento {intentos + 1}/{max_intentos} - Usuario: ")
    clave_ingresada = input("Clave: ")

    if usuario_ingresado == usuario_correcto and clave_ingresada == clave_correcta:
        print("Acceso concedido.")
        while True:
            print("1) Ver estado de inscripción")
            print("2) Cambiar clave")
            print("3) Mostrar mensaje motivacional")
            print("4) Salir")
            opcion = input("Opción: ")

            if not opcion.isdigit():
                print("Error: ingrese un número válido.")
                continue

            opcion = int(opcion)

            if opcion < 1 or opcion > 4:
                print("Error: opción fuera de rango.")
                continue

            if opcion == 1:
                print("Inscripto")
            elif opcion == 2:
                nueva_clave = input("Ingrese la nueva clave: ")
                confirmacion_clave = input("Confirme la nueva clave: ")

                if nueva_clave != confirmacion_clave:
                    print("Error: las claves no coinciden. Intente nuevamente.")
                    continue

                if len(nueva_clave) < 6:
                    print("Error: la nueva clave debe tener al menos 6 caracteres. Intente nuevamente.")
                    continue

                clave_correcta = nueva_clave
                print("Clave cambiada exitosamente.")
            elif opcion == 3:
                print("¡Sigue adelante, estás haciendo un gran trabajo!")
            elif opcion == 4:
                print("Saliendo del sistema. ¡Hasta luego!")
                break
        break
    else:
        print("Error: credenciales inválidas.")
        intentos += 1
else:
    print("Cuenta bloqueada.")

print("Ejercicio 3: Agenda de Turnos con Nombres (sin listas)")
nombre_operador = input("Por favor, ingrese el nombre del operador: ")
close = True
lunes = 4
paciente1_lunes = ""
paciente2_lunes = ""
paciente3_lunes = ""
paciente4_lunes = ""

martes = 3
paciente1_martes = ""
paciente2_martes = ""
paciente3_martes = ""
while close:
    print("Menú:")
    print("1. Reservar turno")
    print("2. Cancelar turno")
    print("3. Ver agenda del día")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")
    opcion = input("Seleccione una opción (1-5): ")

    if not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 5:
        print("Opción inválida. Por favor, seleccione una opción del 1 al 5.")
        continue

    opcion = int(opcion)
    
    if opcion == 1:
        dia = input("Seleccione el día (1=Lunes, 2=Martes): ")
        if dia == "1":
            if lunes > 0:
                nombre_paciente = input("Ingrese el nombre del paciente: ")
                if not nombre_paciente.isalpha():
                    print("Error: El nombre debe contener solo letras. Intente nuevamente.")
                    continue
                if nombre_paciente == paciente1_lunes or nombre_paciente == paciente2_lunes or nombre_paciente == paciente3_lunes or nombre_paciente == paciente4_lunes:
                    print("Error: El paciente ya tiene un turno reservado para el Lunes. Intente con otro paciente.")
                    continue
                if paciente1_lunes == "":
                    paciente1_lunes = nombre_paciente
                elif paciente2_lunes == "":
                    paciente2_lunes = nombre_paciente
                elif paciente3_lunes == "":
                    paciente3_lunes = nombre_paciente
                elif paciente4_lunes == "":
                    paciente4_lunes = nombre_paciente
                lunes -= 1
                print(f"Turno reservado para {nombre_paciente} el Lunes.")
            else:
                print("No hay turnos disponibles para el Lunes.")
        elif dia == "2":
            if martes > 0:
                nombre_paciente = input("Ingrese el nombre del paciente: ")
                if not nombre_paciente.isalpha():
                    print("Error: El nombre debe contener solo letras. Intente nuevamente.")
                    continue
                if nombre_paciente == paciente1_martes or nombre_paciente == paciente2_martes or nombre_paciente == paciente3_martes:
                    print("Error: El paciente ya tiene un turno reservado para el Martes. Intente con otro paciente.")
                    continue
                if paciente1_martes == "":
                    paciente1_martes = nombre_paciente
                elif paciente2_martes == "":
                    paciente2_martes = nombre_paciente
                elif paciente3_martes == "":
                    paciente3_martes = nombre_paciente
                martes -= 1
                print(f"Turno reservado para {nombre_paciente} el Martes.")
            else:
                print("No hay turnos disponibles para el Martes.")
        else:
            print("Día inválido. Por favor, seleccione 1 para Lunes o 2 para Martes.")

    elif opcion == 2:
        dia = input("Seleccione el día (1=Lunes, 2=Martes): ")
        if dia == "1":
            nombre_paciente = input("Ingrese el nombre del paciente a cancelar: ")
            if not nombre_paciente.isalpha():
                print("Error: El nombre debe contener solo letras. Intente nuevamente.")
                continue
            if nombre_paciente == paciente1_lunes:
                paciente1_lunes = ""
                lunes += 1
                print(f"Turno cancelado para {nombre_paciente} el Lunes.")
            elif nombre_paciente == paciente2_lunes:
                paciente2_lunes = ""
                lunes += 1
                print(f"Turno cancelado para {nombre_paciente} el Lunes.")
            elif nombre_paciente == paciente3_lunes:
                paciente3_lunes = ""
                lunes += 1
                print(f"Turno cancelado para {nombre_paciente} el Lunes.")
            elif nombre_paciente == paciente4_lunes:
                paciente4_lunes = ""
                lunes += 1
                print(f"Turno cancelado para {nombre_paciente} el Lunes.")
            else:
                print("No se encontró un turno reservado para ese paciente el Lunes.")
        elif dia == "2":
            nombre_paciente = input("Ingrese el nombre del paciente a cancelar: ")
            if not nombre_paciente.isalpha():
                print("Error: El nombre debe contener solo letras. Intente nuevamente.")
                continue
            if nombre_paciente == paciente1_martes:
                paciente1_martes = ""
                martes += 1
                print(f"Turno cancelado para {nombre_paciente} el Martes.")
            elif nombre_paciente == paciente2_martes:
                paciente2_martes = ""
                martes += 1
                print(f"Turno cancelado para {nombre_paciente} el Martes.")
            elif nombre_paciente == paciente3_martes:
                paciente3_martes = ""
                martes += 1
                print(f"Turno cancelado para {nombre_paciente} el Martes.")
            else:
                print("No se encontró un turno reservado para ese paciente el Martes.")
        else:
            print("Día inválido. Por favor, seleccione 1 para Lunes o 2 para Martes.")

    elif opcion == 3:
        # Aquí se implementaría la lógica para mostrar la agenda del día
        dia = input("Seleccione el día (1=Lunes, 2=Martes): ")
        if dia == "1":
            print("Agenda del Lunes:")
            if paciente1_lunes != "":
                print(f"  Turno 1: {paciente1_lunes}")
            else:
                print("  Turno 1: (libre)")
            if paciente2_lunes != "":
                print(f"  Turno 2: {paciente2_lunes}")
            else:
                print("  Turno 2: (libre)")
            if paciente3_lunes != "":
                print(f"  Turno 3: {paciente3_lunes}")
            else:
                print("  Turno 3: (libre)")
            if paciente4_lunes != "":
                print(f"  Turno 4: {paciente4_lunes}")
            else:
                print("  Turno 4: (libre)")
        elif dia == "2":
            print("Agenda del Martes:")
            if paciente1_martes != "":
                print(f"  Turno 1: {paciente1_martes}")
            else:
                print("  Turno 1: (libre)")
            if paciente2_martes != "":
                print(f"  Turno 2: {paciente2_martes}")
            else:
                print("  Turno 2: (libre)")
            if paciente3_martes != "":
                print(f"  Turno 3: {paciente3_martes}")
            else:
                print("  Turno 3: (libre)")
        else:
            print("Día inválido. Por favor, seleccione 1 para Lunes o 2 para Martes.")

    elif opcion == 4:
        # Aquí se implementaría la lógica para mostrar el resumen general
        print("Resumen general:")
        print(f"  Lunes - Turnos ocupados: {4 - lunes}, Turnos disponibles: {lunes}")
        print(f"  Martes - Turnos ocupados: {3 - martes}, Turnos disponibles: {martes}")
        if (4 - lunes) > (3 - martes):
            print("  Día con más turnos ocupados: Lunes")
        elif (3 - martes) > (4 - lunes):
            print("  Día con más turnos ocupados: Martes")
        else:
            print("  Ambos días tienen la misma cantidad de turnos ocupados")

    elif opcion == 5:
        print("Cerrando sistema. ¡Hasta luego!")
        close = False

print("Ejercicio 4: Escape Room: La Bóveda")
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""

racha_forzar = 0  # Para la regla anti-spam

# Validación de nombre
nombre = input("Ingrese nombre del agente: ")
while not nombre.isalpha():
    nombre = input("Error. Ingrese solo letras: ")

print(f"\nBienvenido, agente {nombre}.\n")

# Bucle principal del juego
while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and not alarma:

    # Regla de bloqueo por alarma
    if alarma and tiempo <= 3 and cerraduras_abiertas < 3:
        print("El sistema se bloqueó por la alarma. PERDISTE.")
        break

    # Mostrar estado
    print("\n--- ESTADO ---")
    print(f"Energía: {energia}")
    print(f"Tiempo: {tiempo}")
    print(f"Cerraduras abiertas: {cerraduras_abiertas}")
    print(f"Alarma: {alarma}")
    print(f"Código parcial: {codigo_parcial}")

    # Menú
    print("\n1. Forzar cerradura (-20 energía, -2 tiempo)")
    print("2. Hackear panel (-10 energía, -3 tiempo)")
    print("3. Descansar (+15 energía, -1 tiempo)")

    opcion = input("Elija una opción: ")
    while not opcion.isdigit() or int(opcion) not in [1, 2, 3]:
        opcion = input("Opción inválida. Elija 1, 2 o 3: ")

    opcion = int(opcion)

    # OPCIÓN 1: Forzar cerradura
    if opcion == 1:
        energia -= 20
        tiempo -= 2
        racha_forzar += 1

        # Regla anti-spam
        if racha_forzar == 3:
            print("Forzaste demasiadas veces seguidas. La cerradura se trabó.")
            alarma = True
            racha_forzar = 0

        # Riesgo de alarma si la energía es baja
        if energia < 40:
            numero = input("Riesgo de alarma. Elegí un número del 1 al 3: ")
            while not numero.isdigit() or int(numero) not in [1, 2, 3]:
                numero = input("Número inválido. Elegí 1, 2 o 3: ")

            if int(numero) == 3:
                print("Se activó la alarma.")
                alarma = True

        # Abrir cerradura si no hay alarma
        if not alarma:
            cerraduras_abiertas += 1
            print("Abriste una cerradura.")

    # OPCIÓN 2: Hackear panel
    elif opcion == 2:
        energia -= 10
        tiempo -= 3
        racha_forzar = 0  # corta la racha

        print("\nHackeando...")
        for i in range(4):
            print(f"Progreso {i+1}/4")
            codigo_parcial += "A"

        # Si llega a 8 caracteres
        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("El sistema abrió una cerradura automáticamente.")

    # OPCIÓN 3: Descansar
    elif opcion == 3:
        tiempo -= 1
        racha_forzar = 0  # corta la racha

        energia += 15
        if energia > 100:
            energia = 100

        if alarma:
            energia -= 10
            print("Descansar con alarma activa consume energía extra.")

        print("Descansaste.")

if cerraduras_abiertas == 3:
    print("¡VICTORIA! Abriste la bóveda.")
elif energia <= 0 or tiempo <= 0:
    print("Te quedaste sin recursos. PERDISTE.")


print ("Ejercicio 5: Escape Room: La Arena del Gladiador")
print("--- BIENVENIDO A LA ARENA ---")

# Validación del nombre
nombre = input("Nombre del Gladiador: ")
while not nombre.isalpha():
    print("Error: Solo se permiten letras.")
    nombre = input("Nombre del Gladiador: ")

vida_jugador = 100
vida_enemigo = 100
pociones = 3
danio_pesado = 15
danio_enemigo = 12
turno_jugador = True 

print("\n=== INICIO DEL COMBATE ===")

while vida_jugador > 0 and vida_enemigo > 0:

    if turno_jugador:
        print("\n=== NUEVO TURNO ===")
        print(f"{nombre} (HP: {vida_jugador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}")

        print("Elige acción:")
        print("1. Ataque Pesado")
        print("2. Ráfaga Veloz")
        print("3. Curar")

        opcion = input("Opción: ")

        # Validación de opción
        while not opcion.isdigit() or int(opcion) not in [1, 2, 3]:
            print("Error: Ingrese un número válido.")
            opcion = input("Opción: ")

        opcion = int(opcion)

        if opcion == 1:
            if vida_enemigo < 20:
                danio = danio_pesado * 1.5
                print("¡Golpe crítico!")
            else:
                danio = danio_pesado

            vida_enemigo -= danio
            print(f"¡Atacaste al enemigo por {danio} puntos de daño!")

        elif opcion == 2:
            print(">> ¡Inicias una ráfaga de golpes!")
            for i in range(3):
                vida_enemigo -= 5
                print("> Golpe conectado por 5 de daño")

        elif opcion == 3:
            if pociones > 0:
                vida_jugador += 30
                pociones -= 1
                print("Te curaste 30 HP.")
            else:
                print("¡No quedan pociones!")

        # Turno pasa al enemigo
        turno_jugador = False

    else:
        if vida_enemigo > 0:
            vida_jugador -= danio_enemigo
            print(f">> ¡El enemigo te atacó por {danio_enemigo} puntos de daño!")

        turno_jugador = True

print("\n=== FIN DEL COMBATE ===")

if vida_jugador > 0:
    print(f"¡VICTORIA! {nombre} ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")
