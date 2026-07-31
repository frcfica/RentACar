from categorias import AutoSuv, Camioneta, Camion, Transporte

def mostrar_ficha_y_cotizacion(vehiculo, dias):
    print("\n" + "="*45)
    print("        FICHA TECNICA DEL VEHICULO        ")
    print("="*45)
    print(f"Marca/Modelo : {vehiculo.marca} {vehiculo.modelo}")
    print(f"Capacidad    : {vehiculo.capacidad_personas} pasajeros")
    print(f"Traccion     : {vehiculo.tipo_traccion}")
    print(f"Rendimiento  : {vehiculo.rendimiento_kml} km/l")
    
    total = vehiculo.calcular_cotizacion(dias)
    
    total_formateado = f"{total:,.0f}".replace(",", ".")
    precio_dia_formateado = f"{vehiculo.get_precio_diario():,.0f}".replace(",", ".")
    
    print("-" * 45)
    print(f"Dias de arriendo : {dias}")
    print(f"Tarifa base dia  : ${precio_dia_formateado}")
    print(f"PRESUPUESTO FINAL: ${total_formateado}")
    print("="*45 + "\n")

def menu_principal():
    while True:
        print("\n--- SISTEMA DE COTIZACION: RENT A TRANS ---")
        print("1. Iniciar Asesor de arriendo")
        print("2. Salir")
        opcion = input("Seleccione una opcion: ")

        if opcion == "2":
            print("Saliendo del sistema...")
            break
        elif opcion != "1":
            print("Opcion invalida.")
            continue

        try:
            personas = int(input("\nCuantas personas van a viajar?: "))
            dias = int(input("Cuantos dias durara el arriendo?: "))
        except ValueError:
            print("Por favor, ingrese numeros validos.")
            continue

        print("\nQue tipo de terreno o uso le vas a dar?")
        print("1. Ciudad o carretera")
        print("2. Nieve / Playa / Tierra (4x4)")
        print("3. Trabajo de carga o construccion")
        print("4. Traslado de personal")
        terreno = input("Elige una opcion (1-4): ")

        vehiculo_sugerido = None

        if terreno == "1":
            vehiculo_sugerido = AutoSuv("Yaris")
        elif terreno == "2":
            vehiculo_sugerido = Camioneta("L200") 
        elif terreno == "3":
            vehiculo_sugerido = Camion("Fighter")
        elif terreno == "4":
            vehiculo_sugerido = Transporte("Sprinter")
        else:
            print("Opcion de uso invalida.")
            continue

        if personas > vehiculo_sugerido.capacidad_personas:
            print(f"\n[!] ALERTA: El vehiculo sugerido ({vehiculo_sugerido.modelo}) se queda corto de espacio para {personas} personas.")
            print("Te sugerimos pasar a la opcion de Transporte (Buses/Vans).")
            
            respuesta = input("Deseas armar un presupuesto con esta opcion mas amplia? (Si/No): ").strip().lower()
            
            if respuesta == "si":
                vehiculo_sugerido = Transporte("Sprinter") 
                print("\nExcelente, hemos actualizado la cotizacion.")
            else:
                print("\nPor temas de seguridad y normativas vigentes, no arrendamos vehiculos sobrepoblados.")
                print("Cancelando operacion...\n")
                continue 

        mostrar_ficha_y_cotizacion(vehiculo_sugerido, dias)

if __name__ == "__main__":
    menu_principal()