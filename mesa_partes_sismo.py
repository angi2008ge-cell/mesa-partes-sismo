# ==========================================================
#SISMO ( SANTA ANITA)
# ==========================================================

import os
import matplotlib.pyplot as plt

ARCHIVO = "solicitudes_sismo.txt"

# 1. VALIDACIÓN DE DNI
def validar_dni():
    """Valida que el DNI tenga exactamente 8 dígitos numéricos."""
    while True:
        dni = input("DNI (8 dígitos): ").strip()
        if len(dni) == 8 and dni.isdigit():
            return dni
        print("  [!] DNI inválido: debe tener exactamente 8 números.")


# 2. CÁLCULO DE PRIORIDAD SEGÚN GRAVEDAD REAL
def calcular_prioridad(tipo_emergencia, heridos, estado_vivienda):
    """
    Regla de urgencia:
    - CRÍTICO: 5 o más heridos O vivienda colapsada.
    - ALTO: 1 a 4 heridos O requerimiento de atención/ayuda.
    - MEDIO: 0 heridos con vivienda inhabitable.
    - BAJO: 0 heridos y vivienda sin daño / daño leve.
    """
    if heridos >= 5 or estado_vivienda == "colapsada":
        return "CRÍTICO"
    elif heridos > 0 or tipo_emergencia == "medica" or tipo_emergencia == "ayuda":
        return "ALTO"
    elif estado_vivienda == "inhabitable":
        return "MEDIO"
    else:
        return "BAJO"


# 3. ALMACENAMIENTO EN TXT (f-strings directas, sin concatenar con '+')
def leer_solicitudes():
    """Lee el archivo de texto y devuelve la lista de solicitudes."""
    solicitudes = []
    if not os.path.exists(ARCHIVO):
        return solicitudes
    with open(ARCHIVO, "r") as archivo:
        for linea in archivo:
            partes = linea.strip().split("|")
            if len(partes) == 7:
                solicitudes.append({
                    "codigo": partes[0],
                    "dni": partes[1],
                    "nombres": partes[2],
                    "distrito": partes[3],
                    "tipo": partes[4],
                    "heridos": int(partes[5]),
                    "prioridad": partes[6]
                })
    return solicitudes


def guardar_en_archivo(solicitud):
    """Guarda una solicitud en solicitudes_sismo.txt usando f-string limpia."""
    linea = f"{solicitud['codigo']}|{solicitud['dni']}|{solicitud['nombres']}|{solicitud['distrito']}|{solicitud['tipo']}|{solicitud['heridos']}|{solicitud['prioridad']}\n"
    with open(ARCHIVO, "a") as archivo:
        archivo.write(linea)


def generar_codigo():
    """Genera el código correlativo SIS-0001, SIS-0002..."""
    cantidad = len(leer_solicitudes())
    num = cantidad + 1
    return f"SIS-{str(num).zfill(4)}"


# 4. REGISTRAR SOLICITUD
def registrar_solicitud():
    """Registra los datos de la solicitud en el distrito Óvalo Santa Anita."""
    print("\n--- NUEVA SOLICITUD DE EMERGENCIA ---")
    dni = validar_dni()
    nombres = input("Nombres y apellidos completos: ").strip().title()
    distrito = "Santa Anita"
    print(f"Distrito asignado: {distrito}")

    print("\nTipo de emergencia:")
    print("  1. Atención médica")
    print("  2. Ayuda humanitaria (alimentos / carpas)")
    print("  3. Daño físico a la vivienda")
    opc_t = input("Elija una opción (1-3): ").strip()
    if opc_t == "1":
        tipo = "medica"
    elif opc_t == "2":
        tipo = "ayuda"
    else:
        tipo = "dano"

    heridos_input = input("Número de personas heridas/afectadas: ").strip()
    if heridos_input.isdigit():
        heridos = int(heridos_input)
    else:
        heridos = 0

    print("\nEstado de la vivienda:")
    print("  1. Colapsada")
    print("  2. Inhabitable")
    print("  3. Sin daño / Daño leve")
    opc_v = input("Elija una opción (1-3): ").strip()
    if opc_v == "1":
        vivienda = "colapsada"
    elif opc_v == "2":
        vivienda = "inhabitable"
    else:
        vivienda = "leve"

    prioridad = calcular_prioridad(tipo, heridos, vivienda)
    codigo = generar_codigo()

    solicitud = {
        "codigo": codigo,
        "dni": dni,
        "nombres": nombres,
        "distrito": distrito,
        "tipo": tipo,
        "heridos": heridos,
        "prioridad": prioridad
    }

    guardar_en_archivo(solicitud)

    print("\n==========================================================")
    print("  ¡SOLICITUD REGISTRADA EXITOSAMENTE!")
    print(f"  Código de trámite : {codigo}")
    print(f"  Distrito          : {distrito}")
    print(f"  Heridos           : {heridos}")
    print(f"  Nivel de urgencia : {prioridad}")
    print("==========================================================")


# 5. MOSTRAR REPORTE
def generar_reporte():
    """Muestra el reporte de solicitudes registradas."""
    solicitudes = leer_solicitudes()
    if len(solicitudes) == 0:
        print("\nNo hay solicitudes registradas todavía.")
        return

    print("\n=== REPORTE DE SOLICITUDES (ÓVALO SANTA ANITA) ===")
    print(f"Total de solicitudes: {len(solicitudes)}")
    print("----------------------------------------------------------")
    for s in solicitudes:
        print(f"Código   : {s['codigo']}")
        print(f"DNI      : {s['dni']}")
        print(f"Ciudadano: {s['nombres']}")
        print(f"Distrito : {s['distrito']}")
        print(f"Heridos  : {s['heridos']}")
        print(f"Urgencia : {s['prioridad']}")
        print("----------------------------------------------------------")


# 6. GENERAR GRÁFICO DE BARRAS (plt.bar + plt.show)
def generar_grafico():
    """Genera el gráfico de barras por nivel de urgencia."""
    solicitudes = leer_solicitudes()
    if len(solicitudes) == 0:
        print("\nNo hay datos para generar el gráfico.")
        return

    niveles = ["CRÍTICO", "ALTO", "MEDIO", "BAJO"]
    cantidades = []

    for n in niveles:
        conteo = 0
        for s in solicitudes:
            if s["prioridad"] == n:
                conteo += 1
        cantidades.append(conteo)

    plt.figure(figsize=(7, 4))
    plt.bar(niveles, cantidades)
    plt.title("Reportes por Nivel de Prioridad\nÓvalo Santa Anita")
    plt.xlabel("Nivel de Prioridad")
    plt.ylabel("Cantidad de Solicitudes")
    plt.show()


# 7. MENÚ PRINCIPAL (4 OPCIONES)
def mostrar_menu():
    print("\n==== MESA DE PARTES DIGITAL - SISMO ====")
    print("1. Registrar nueva solicitud")
    print("2. Ver reporte por urgencia")
    print("3. Generar gráfico de barras")
    print("4. Salir")


def main():
    while True:
        mostrar_menu()
        opcion = input("Opción: ").strip()
        if opcion == "1":
            registrar_solicitud()
        elif opcion == "2":
            generar_reporte()
        elif opcion == "3":
            generar_grafico()
        elif opcion == "4":
            print(f"Hasta pronto. Los datos quedaron guardados en {ARCHIVO}")
            break
        else:
            print("  [!] Opción no válida.")


if __name__ == "__main__":
    main()