# Cajeto automatico 
print("*** Bienvenido al cajero automatico ***")
Salir = False
Saldo = 500 # Saldo inicial


while not Salir:

    # Opciones a elejir
    print(""" Operaciones que puedes realizar:
          1. Consultar Saldo
          2. Retirar
          3. Depositar
          4. Salir
    """)

    Opcion = int(input("Escoje una opcion: "))

    if Opcion == 1: # Saldo actual del usuario 

        print(f"Tu saldo actual es de: ${Saldo:.2f} \n ")
    elif Opcion == 2: # Metodo de retiro 

        dinero_retirar = float(input("Cuanto deseas retirar: "))

        if dinero_retirar > Saldo:
            print("No cuentas con suficiente presupuesto \n")
        else:

            Saldo = Saldo - dinero_retirar

            print(f""" Haz retirado con exito
            Haz retirado {dinero_retirar:.2f}. Saldo actual: ${Saldo:.2f}\n""") #Nota el :.2f es un caracter que se puede agregar para darle mas detalle 
        
    elif Opcion == 3: # Metodo de deposito  
        depositar_dinero = float(input("Cuanto deseas depositar: "))

        if depositar_dinero <= 0:
            print("Cantidad no valida")
        else:

            Saldo += depositar_dinero # Nota: Esta es una manera de hacerlo con += pero tambien se puede actualizar la variable de saldo con la misma variable como en la linea 30 saldo = saldo - dinero_retirar

            print(f"""Deposito exitoso
                Haz depositado: {depositar_dinero:.2f}
                Tu saldo actual es: ${Saldo:.2f} \n""")
        
    elif Opcion == 4: # Salir 
        print("Haz salido con exito. Hasta pronto \n ")
        Salir = True

    else: # Si no hay esa opcion
        print("Opcion no valida. Intente de nuevo... \n")