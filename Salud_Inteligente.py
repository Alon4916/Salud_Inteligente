import math
import sys

def leer_int(mensaje, minimo=None, maximo=None):
    while True:
        try:
            val = int(input(mensaje))
            if minimo is not None and val < minimo:
                print(f"❌ El valor debe ser ≥ {minimo}.")
                continue
            if maximo is not None and val > maximo:
                print(f"❌ El valor debe ser ≤ {maximo}.")
                continue
            return val
        except ValueError:
            print("❌ Entrada inválida. Intenta de nuevo (usa enteros).")

def leer_float(mensaje, minimo=None, maximo=None):
    while True:
        try:
            val = float(input(mensaje))
            if minimo is not None and val < minimo:
                print(f"❌ El valor debe ser ≥ {minimo}.")
                continue
            if maximo is not None and val > maximo:
                print(f"❌ El valor debe ser ≤ {maximo}.")
                continue
            return val
        except ValueError:
            print("❌ Entrada inválida. Intenta de nuevo (usa decimales).")

# ------------------------------
# Menú principal
# ------------------------------

def menu():
    print("======= SALUD INTELIGENTE ========")
    print("1) IMC y clasificación")
    print("2) Sueño recomendado")
    print("3) Tiempo de pantalla (promedio semanal)")
    print("4) Pausas activas y ergonomía")
    print("5) Ver reporte de esta sesión")
    print("6) Salir")

def ver_reporte(historial):
    if not historial:
        print("\nNo hay registros todavía.\n")
        return
    print("\n======= REPORTE DE SESIÓN ========")
    for item in historial:
        if item['modulo'] == 'IMC':
            print(f"IMC: {item['valor']} ({item['clasificacion']})")
        elif item['modulo'] == 'Sueño':
            print(f"- Sueño: {item['estado']}")
        elif item['modulo'] == 'Pantalla':
            print(f"- Pantalla: Promedio: {item['promedio_diario']} h/día | Estado: {item['estado']}")
        elif item['modulo'] == 'Pausas':
            print(f"- Pausas: {item['recordatorios']} recordatorios completados.")
    print("====================================\n")

# ------------------------------
# Módulo IMC
# ------------------------------

def calcular_imc():
    print("\n=== MÓDULO IMC ===")
    peso = leer_float("Ingresa tu peso (kg): ", minimo=20, maximo=400)
    est = leer_float("Ingresa tu estatura (m): ", minimo=0.5, maximo=2.5)
    imc = peso / (est ** 2)
    print(f"\n✅ Tu IMC es: {imc:.2f}")

    # Clasificación OMS (simplificada)
    if imc < 18.5:
        clase = "Bajo peso"
        sugerencia = "Aumenta el aporte calórico con alimentos nutritivos y consulta a un profesional."
    elif imc < 25:
        clase = "Normal"
        sugerencia = "Mantén hábitos saludables y actividad física regular."
    elif imc < 30:
        clase = "Sobrepeso"
        sugerencia = "Considera ajustar tu dieta y aumentar actividad física."
    else:
        clase = "Obesidad"
        sugerencia = "Busca acompañamiento profesional para un plan integral."

    print(f"\n📊 Clasificación: {clase}")
    print(f"Sugerencia: {sugerencia}")
    return {"modulo": "IMC", "valor": round(imc, 2), "clasificacion": clase}

# ------------------------------
# Módulo Sueño
# ------------------------------

def sueno_recomendado():
    print("\n=== MÓDULO SUEÑO RECOMENDADO ===")
    edad = leer_int("Ingresa tu edad: ", minimo=1, maximo=110)
    # Recomendaciones generales (rango típico)
    if edad < 3:
        rango = (12, 17)
    elif edad < 6:
        rango = (10, 14)
    elif edad < 13:
        rango = (9, 12)
    elif edad < 18:
        rango = (8, 10)
    elif edad < 30:
        rango = (7, 9)
    else:
        rango = (7, 8)

    horas_dormidas = leer_float("¿Cuántas horas dormiste anoche?: ", minimo=0, maximo=24)
    print(f"\n🛌 Recomendado para tu edad: {rango[0]}-{rango[1]} h")

    if horas_dormidas < rango[0]:
        estado = "Déficit"
        consejo = "Duerme más temprano, reduce pantallas antes de dormir y crea una rutina constante."
    elif horas_dormidas > rango[1]:
        estado = "Exceso"
        consejo = "Si duermes más frecuentemente, revisa tu higiene del sueño y hábitos diarios."
    else:
        estado = "Adecuado"
        consejo = "¡Bien! Mantén horarios regulares y evita cafeína tarde."

    print(f"\n🕒 Estado de tu última noche: {estado}")
    print("🔎 Recomendación:")
    print(f"   - Recomendado: {rango[0]}-{rango[1]} h")
    print(f"   - Tu última noche: {horas_dormidas} h")
    print(f"   - Estado actual: {estado}")
    print(f"   - Consejo: {consejo}")
    return {"modulo": "Sueño", "estado": estado}

# ------------------------------
# Módulo Tiempo de Pantalla
# ------------------------------

def tiempo_pantalla():
    print("\n=== MÓDULO TIEMPO DE PANTALLA ===")
    edad = leer_int("Ingresa tu edad: ", minimo=1, maximo=110)

    if edad < 5:
        print("👶 Este módulo no aplica.")
        return {"modulo": "Pantalla", "estado": "No aplica"}
    elif edad <= 17:
        limite = 2
    else:
        limite = 3  # Adultos: procurar ≤ 3h recreativas y pausas frecuentes

    print("\nRegistra tu tiempo promedio diario (en horas) de esta semana:")
    dias = ["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"]
    horas_semana = []
    for dia in dias:
        h = leer_float(f"{dia} (h): ", minimo=0, maximo=24)
        horas_semana.append(h)

    promedio = sum(horas_semana) / 7

    if promedio <= limite:
        estado = "Adecuado"
        consejo = "Incluye pausas activas (20-20-20) y evita pantallas 1h antes de dormir."
    elif promedio <= limite + 1:
        estado = "Medio"
        consejo = "Reduce 15-30 min/día o añade 1-2 pausas activas adicionales."
    else:
        estado = "Alto"
        consejo = "Establece franjas sin pantallas y metas de reducción progresiva (~30 min/día)."

    print(f"\n📊 Estado: {estado}")
    print(f"Consejo: {consejo}")
    return {"modulo": "Pantalla", "promedio_diario": round(promedio, 2), "limite": limite, "estado": estado}

# ------------------------------
# Módulo Pausas Activas
# ------------------------------

def pausas_activas():
    print("\n=== MÓDULO PAUSAS & ERGONOMÍA ===")
    print("Regla 20-20-20: cada 20 minutos, mira algo a 6 metros (20 pies) por 20 segundos.")
    print("Postura: pies apoyados, espalda recta, pantalla a la altura de los ojos.")
    print("Hidratación: 6–8 vasos de agua al día (ajusta por clima/actividad).")
    print("Te daré 3 recordatorios. Presiona Enter para continuar cada uno.\n")

    recordatorios = [
        "🔔 Parpadea intencionalmente 10 veces para lubricar tus ojos.",
        "🔔 Rota hombros y cuello suavemente por 30 segundos.",
        "🔔 Levántate, estírate y da 20 pasos."
    ]

    for recordatorio in recordatorios:
        input(recordatorio + " (Enter para continuar)")

    print('\n✅ ¡Listo! Integra estas pausas en tu rutina.\n')
    return {"modulo": "Pausas", "recordatorios": len(recordatorios)}

# ------------------------------
# Función principal
# ------------------------------

def main():
    historial = []
    opcion = 0
    while opcion != 6:
        menu()
        opcion = leer_int("Elige una opción: ", minimo=1, maximo=6)

        if opcion == 1:
            historial.append(calcular_imc())
        elif opcion == 2:
            historial.append(sueno_recomendado())
        elif opcion == 3:
            historial.append(tiempo_pantalla())
        elif opcion == 4:
            historial.append(pausas_activas())
        elif opcion == 5:
            ver_reporte(historial)
        elif opcion == 6:
            print("\n^^ Gracias por usar Salud Inteligente.\n")
            print("\n^^ Aviso: Esta app es educativa y no sustituye asesoría médica.\n")
            break

# Llamada a la función principal
if __name__ == "__main__":
    main()

