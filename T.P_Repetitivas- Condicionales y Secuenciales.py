# Act 1-“Caja del Kiosco” Validacion de nombre
print("Por favor ingrese nu nombre a continuacio.")
nombre = input("Cliente: ")
while nombre == "" or nombre.isalpha() == False:
    print("Error: ingrese un nombre válido (solo letras).")
    nombre = input("Cliente: ")

# Voy a validar la cantidad de productos que se ingresen
cantidad = input("Cantidad de productos: ")
while cantidad.isdigit() == False or int(cantidad) <= 0:
    print("Error: ingrese una cantidad válida mayor que 0.")
    cantidad = input("Cantidad de productos: ")

cantidad = int(cantidad)

total_sin_descuentos = 0
total_con_descuentos = 0

# Productos
for i in range(cantidad):
    precio = input(f"Producto {i + 1} - Precio: ")
    while precio.isdigit() == False:
        print("Error: el precio debe ser un número entero.")
        precio = input(f"Producto {i + 1} - Precio: ")

    precio = int(precio)

    descuento = input(f"Producto {i + 1} - ¿Tiene descuento? (S/N): ").lower()
    while descuento != "s" and descuento != "n":
        print("Error: ingrese S o N.")
        descuento = input(f"Producto {i + 1} - ¿Tiene descuento? (S/N): ").lower()

    total_sin_descuentos += precio

    if descuento == "s":
        precio_final = precio - (precio * 0.10)
    else:
        precio_final = precio

    total_con_descuentos += precio_final

# Sacaremos el calculo finale
ahorro_total = total_sin_descuentos - total_con_descuentos
promedio = total_con_descuentos / cantidad

# Mostrar resultados
print("\n--- RESUMEN DE COMPRA ---")
print("Cliente:", nombre)
print(f"Total sin descuentos: ${total_sin_descuentos}")
print(f"Total con descuentos: ${total_con_descuentos:.2f}")
print(f"Ahorro: ${ahorro_total:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")

# Act 2- “Acceso al Campus y Menú Seguro”

# Ejercicio 2 - Acceso al Campus y Menú Seguro

# Credencial
usuario_correcto = "alumno"
clave_correcta = "python123"

intentos = 0
acceso = False

# Login con máximo 3 intentos
while intentos < 3 and acceso == False:
    print(f"Intento {intentos + 1}/3")
    usuario = input("Usuario: ")
    clave = input("Clave: ")

    if usuario == usuario_correcto and clave == clave_correcta:
        acceso = True
        print("Acceso concedido.")
    else:
        print("Error: credenciales inválidas.")
        intentos += 1

# Si falla 3 veces
if acceso == False:
    print("Cuenta bloqueada.")

# Si entra correctamente, mostrar menú
while acceso == True:
    print("\n1. Ver estado de inscripción")
    print("2. Cambiar clave")
    print("3. Mostrar mensaje motivacional")
    print("4. Salir")

    opcion = input("Opción: ")

    # Validar que sea número
    while opcion.isdigit() == False:
        print("Error: ingrese un número válido.")
        opcion = input("Opción: ")

    opcion = int(opcion)

    # Validar rango
    while opcion < 1 or opcion > 4:
        print("Error: opción fuera de rango.")
        opcion = input("Opción: ")

        while opcion.isdigit() == False:
            print("Error: ingrese un número válido.")
            opcion = input("Opción: ")

        opcion = int(opcion)

    # Opciones del menú
    if opcion == 1:
        print("Inscripto")

    elif opcion == 2:
        nueva_clave = input("Nueva clave: ")

        while len(nueva_clave) < 6:
            print("Error: mínimo 6 caracteres.")
            nueva_clave = input("Nueva clave: ")

        confirmacion = input("Confirmar nueva clave: ")

        while confirmacion != nueva_clave:
            print("Error: las claves no coinciden.")
            confirmacion = input("Confirmar nueva clave: ")

        clave_correcta = nueva_clave
        print("Clave cambiada correctamente.")

    elif opcion == 3:
        print("Seguí practicando, vas muy bien.")

    elif opcion == 4:
        print("Saliendo del sistema...")
        acceso = False

# Act 3
# Ejercicio 3 - Agenda de Turnos 

operador = input("Nombre del operador: ")

while operador == "" or operador.isalpha() == False:
    print("Error: ingrese solo letras.")
    operador = input("Nombre del operador: ")

lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

opcion = ""

while opcion != "5":
    print("\n--- AGENDA DE TURNOS ---")
    print("1. Reservar turno")
    print("2. Cancelar turno")
    print("3. Ver agenda del día")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")

    opcion = input("Opción: ")

    while opcion.isdigit() == False or int(opcion) < 1 or int(opcion) > 5:
        print("Error: ingrese una opción válida.")
        opcion = input("Opción: ")

    # Opción 1: Reservar turno
    if opcion == "1":
        dia = input("Día (1=Lunes, 2=Martes): ")

        while dia.isdigit() == False or int(dia) < 1 or int(dia) > 2:
            print("Error: ingrese 1 o 2.")
            dia = input("Día (1=Lunes, 2=Martes): ")

        paciente = input("Nombre del paciente: ")

        while paciente == "" or paciente.isalpha() == False:
            print("Error: ingrese solo letras.")
            paciente = input("Nombre del paciente: ")

        if dia == "1":
            # Verificar si se repite el lunes
            if paciente == lunes1 or paciente == lunes2 or paciente == lunes3 or paciente == lunes4:
                print("Error: ese paciente ya tiene turno el Lunes.")
            else:
                # Guardar en el primer lugar libre
                if lunes1 == "":
                    lunes1 = paciente
                    print("Turno reservado en Lunes - Turno 1.")
                elif lunes2 == "":
                    lunes2 = paciente
                    print("Turno reservado en Lunes - Turno 2.")
                elif lunes3 == "":
                    lunes3 = paciente
                    print("Turno reservado en Lunes - Turno 3.")
                elif lunes4 == "":
                    lunes4 = paciente
                    print("Turno reservado en Lunes - Turno 4.")
                else:
                    print("No hay turnos disponibles para Lunes.")

        elif dia == "2":
            # Verificar si se repite el martes
            if paciente == martes1 or paciente == martes2 or paciente == martes3:
                print("Error: ese paciente ya tiene turno el Martes.")
            else:
                # Guardar en el primer lugar libre
                if martes1 == "":
                    martes1 = paciente
                    print("Turno reservado en Martes - Turno 1.")
                elif martes2 == "":
                    martes2 = paciente
                    print("Turno reservado en Martes - Turno 2.")
                elif martes3 == "":
                    martes3 = paciente
                    print("Turno reservado en Martes - Turno 3.")
                else:
                    print("No hay turnos disponibles para Martes.")

    # Opción 2: Cancelar turno
    elif opcion == "2":
        dia = input("Día (1=Lunes, 2=Martes): ")

        while dia.isdigit() == False or int(dia) < 1 or int(dia) > 2:
            print("Error: ingrese 1 o 2.")
            dia = input("Día (1=Lunes, 2=Martes): ")

        paciente = input("Nombre del paciente a cancelar: ")

        while paciente == "" or paciente.isalpha() == False:
            print("Error: ingrese solo letras.")
            paciente = input("Nombre del paciente a cancelar: ")

        if dia == "1":
            if paciente == lunes1:
                lunes1 = ""
                print("Turno cancelado en Lunes - Turno 1.")
            elif paciente == lunes2:
                lunes2 = ""
                print("Turno cancelado en Lunes - Turno 2.")
            elif paciente == lunes3:
                lunes3 = ""
                print("Turno cancelado en Lunes - Turno 3.")
            elif paciente == lunes4:
                lunes4 = ""
                print("Turno cancelado en Lunes - Turno 4.")
            else:
                print("Ese paciente no tiene turno en Lunes.")

        elif dia == "2":
            if paciente == martes1:
                martes1 = ""
                print("Turno cancelado en Martes - Turno 1.")
            elif paciente == martes2:
                martes2 = ""
                print("Turno cancelado en Martes - Turno 2.")
            elif paciente == martes3:
                martes3 = ""
                print("Turno cancelado en Martes - Turno 3.")
            else:
                print("Ese paciente no tiene turno en Martes.")

    # Opción 3: Ver agenda del día
    elif opcion == "3":
        dia = input("Día (1=Lunes, 2=Martes): ")

        while dia.isdigit() == False or int(dia) < 1 or int(dia) > 2:
            print("Error: ingrese 1 o 2.")
            dia = input("Día (1=Lunes, 2=Martes): ")

        if dia == "1":
            print("\nAgenda del Lunes")
            if lunes1 == "":
                print("Turno 1: (libre)")
            else:
                print("Turno 1:", lunes1)

            if lunes2 == "":
                print("Turno 2: (libre)")
            else:
                print("Turno 2:", lunes2)

            if lunes3 == "":
                print("Turno 3: (libre)")
            else:
                print("Turno 3:", lunes3)

            if lunes4 == "":
                print("Turno 4: (libre)")
            else:
                print("Turno 4:", lunes4)

        elif dia == "2":
            print("\nAgenda del Martes")
            if martes1 == "":
                print("Turno 1: (libre)")
            else:
                print("Turno 1:", martes1)

            if martes2 == "":
                print("Turno 2: (libre)")
            else:
                print("Turno 2:", martes2)

            if martes3 == "":
                print("Turno 3: (libre)")
            else:
                print("Turno 3:", martes3)

    # Opción 4: Ver resumen general
    elif opcion == "4":
        ocupados_lunes = 0
        ocupados_martes = 0

        if lunes1 != "":
            ocupados_lunes += 1
        if lunes2 != "":
            ocupados_lunes += 1
        if lunes3 != "":
            ocupados_lunes += 1
        if lunes4 != "":
            ocupados_lunes += 1

        if martes1 != "":
            ocupados_martes += 1
        if martes2 != "":
            ocupados_martes += 1
        if martes3 != "":
            ocupados_martes += 1

        libres_lunes = 4 - ocupados_lunes
        libres_martes = 3 - ocupados_martes

        print("\n--- RESUMEN GENERAL ---")
        print("Lunes - Ocupados:", ocupados_lunes, "| Libres:", libres_lunes)
        print("Martes - Ocupados:", ocupados_martes, "| Libres:", libres_martes)

        if ocupados_lunes > ocupados_martes:
            print("Día con más turnos: Lunes")
        elif ocupados_martes > ocupados_lunes:
            print("Día con más turnos: Martes")
        else:
            print("Hay empate entre Lunes y Martes.")

print("Hasta luego.")

# Ejercicio 4 - Escape Room: La Bóveda

nombre = input("Nombre del agente: ")

while nombre == "" or nombre.isalpha() == False:
    print("Error: ingrese solo letras.")
    nombre = input("Nombre del agente: ")

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""

racha_forzar = 0
bloqueado = False

# Juego
while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and bloqueado == False:
    print("\n--- ESTADO ACTUAL ---")
    print("Agente:", nombre)
    print("Energía:", energia)
    print("Tiempo:", tiempo)
    print("Cerraduras abiertas:", cerraduras_abiertas)
    print("Alarma:", alarma)
    print("Código parcial:", codigo_parcial)

    print("\n1. Forzar cerradura")
    print("2. Hackear panel")
    print("3. Descansar")
    opcion = input("Opción: ")

    while opcion.isdigit() == False or int(opcion) < 1 or int(opcion) > 3:
        print("Error: ingrese una opción válida.")
        opcion = input("Opción: ")

    # Forzar cerradura
    if opcion == "1":
        energia -= 20
        tiempo -= 2
        racha_forzar += 1

        # Regla anti-spam
        if racha_forzar == 3:
            alarma = True
            print("La cerradura se trabó. Se activó la alarma.")
        else:
            # Riesgo de alarma si la energía está por debajo de 40
            if energia < 40:
                numero = input("Riesgo de alarma. Elegí un número del 1 al 3: ")

                while numero.isdigit() == False or int(numero) < 1 or int(numero) > 3:
                    print("Error: ingrese un número del 1 al 3.")
                    numero = input("Riesgo de alarma. Elegí un número del 1 al 3: ")

                if numero == "3":
                    alarma = True
                    print("Se activó la alarma.")

            if alarma == False:
                cerraduras_abiertas += 1
                print("Abriste una cerradura.")
            else:
                print("No se pudo abrir la cerradura.")

    # Hackear panel
    elif opcion == "2":
        energia -= 10
        tiempo -= 3
        racha_forzar = 0

        print("Iniciando hackeo...")
        for paso in range(1, 5):
            codigo_parcial += "A"
            print("Paso", paso, "- Código:", codigo_parcial)

        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("El hackeo fue exitoso. Se abrió una cerradura.")

    # Descansar
    elif opcion == "3":
        tiempo -= 1
        racha_forzar = 0

        energia += 15
        if energia > 100:
            energia = 100

        if alarma == True:
            energia -= 10
            print("Descansaste, pero la alarma te desgastó.")

        print("Recuperaste energía.")

    # Regla de bloqueo por alarma
    if alarma == True and tiempo <= 3 and cerraduras_abiertas < 3:
        bloqueado = True

# Resultados finales
print("\n--- RESULTADO FINAL ---")

if cerraduras_abiertas == 3:
    print("VICTORIA: abriste la bóveda.")
elif bloqueado == True:
    print("DERROTA: el sistema se bloqueó por la alarma.")
elif energia <= 0 or tiempo <= 0:
    print("DERROTA: te quedaste sin energía o sin tiempo.")

#Act 5
# Ejercicio 5 - La Arena del Gladiador

print("--- BIENVENIDO A LA ARENA ---")

nombre = input("Nombre del Gladiador: ")

while nombre == "" or nombre.isalpha() == False:
    print("Error: Solo se permiten letras.")
    nombre = input("Nombre del Gladiador: ")

vida_jugador = 100
vida_enemigo = 100
pociones = 3
dano_base = 15
dano_enemigo = 12
juego_activo = True
turno_gladiador = True

print("\n=== INICIO DEL COMBATE ===")

while juego_activo == True and vida_jugador > 0 and vida_enemigo > 0:
    if turno_gladiador == True:
        print("\n", nombre, "(HP:", vida_jugador, ") vs Enemigo (HP:", vida_enemigo, ") | Pociones:", pociones)
        print("Elige acción:")
        print("1. Ataque Pesado")
        print("2. Ráfaga Veloz")
        print("3. Curar")

        opcion = input("Opción: ")

        while opcion.isdigit() == False:
            print("Error: Ingrese un número válido.")
            opcion = input("Opción: ")

        while int(opcion) < 1 or int(opcion) > 3:
            print("Error: opción fuera de rango.")
            opcion = input("Opción: ")

            while opcion.isdigit() == False:
                print("Error: Ingrese un número válido.")
                opcion = input("Opción: ")

        opcion = int(opcion)

        # Opción 1: Ataque Pesado
        if opcion == 1:
            dano_final = dano_base

            if vida_enemigo < 20:
                dano_final = dano_base * 1.5
                print("¡Golpe crítico!")

            vida_enemigo -= dano_final
            print(f"¡Atacaste al enemigo por {dano_final} puntos de daño!")

        # Opción 2: Ráfaga Veloz
        elif opcion == 2:
            print(">> ¡Inicias una ráfaga de golpes!")
            for i in range(3):
                vida_enemigo -= 5
                print("> Golpe conectado por 5 de daño")

        # Opción 3: Curar
        elif opcion == 3:
            if pociones > 0:
                vida_jugador += 30
                pociones -= 1
                print("¡Usaste una poción y recuperaste 30 de vida!")
            else:
                print("¡No quedan pociones!")

        # Si el enemigo sigue vivo, contraataca
        if vida_enemigo > 0:
            turno_gladiador = False
        else:
            juego_activo = False

    # Turno del enemigo
    if juego_activo == True and turno_gladiador == False:
        vida_jugador -= dano_enemigo
        print(f"¡El enemigo te atacó por {dano_enemigo} puntos de daño!")
        turno_gladiador = True

    # Control para salir del juego
    if vida_jugador <= 0 or vida_enemigo <= 0:
        juego_activo = False

# Paso 4: resultado final
print("\n--- RESULTADO FINAL ---")

if vida_jugador > 0:
    print(f"¡VICTORIA! {nombre} ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")