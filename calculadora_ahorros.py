"""
CALCULADORA DE AHORROS PERSONALES
==================================
Programa interactivo para gestionar ingresos, gastos y metas de ahorro.
Incluye persistencia de datos mediante JSON y menú visual en consola.

Autor: Sistema de Ahorros
Versión: 1.0
"""

import json
import os
from datetime import datetime

# Archivo de almacenamiento de datos
ARCHIVO_DATOS = "datos_ahorros.json"


# ==================== FUNCIONES DE ARCHIVO ====================

def cargar_datos():
    """
    Carga los datos guardados desde el archivo JSON.
    
    Returns:
        dict: Diccionario con ingresos, gastos, meta y historial.
              Si el archivo no existe, retorna una estructura vacía.
    """
    if os.path.exists(ARCHIVO_DATOS):
        try:
            with open(ARCHIVO_DATOS, 'r', encoding='utf-8') as archivo:
                return json.load(archivo)
        except (json.JSONDecodeError, IOError):
            print("⚠️  Advertencia: No se pudo leer el archivo de datos.")
            return crear_estructura_vacia()
    return crear_estructura_vacia()


def crear_estructura_vacia():
    """
    Crea la estructura inicial de datos vacía.
    
    Returns:
        dict: Estructura con claves para ingresos, gastos, meta y registro.
    """
    return {
        "ingresos": [],
        "gastos": [],
        "meta_ahorro": 0.0,
        "fecha_creacion": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }


def guardar_datos(datos):
    """
    Guarda los datos en el archivo JSON.
    
    Args:
        datos (dict): Diccionario con los datos a guardar.
    
    Returns:
        bool: True si se guardó correctamente, False en caso contrario.
    """
    try:
        with open(ARCHIVO_DATOS, 'w', encoding='utf-8') as archivo:
            json.dump(datos, archivo, indent=4, ensure_ascii=False)
        return True
    except IOError as e:
        print(f"❌ Error al guardar datos: {e}")
        return False


# ==================== FUNCIONES DE VALIDACIÓN ====================

def obtener_numero_positivo(mensaje):
    """
    Solicita un número positivo al usuario con validación.
    
    Args:
        mensaje (str): Mensaje a mostrar al usuario.
    
    Returns:
        float: Número válido ingresado por el usuario.
    """
    while True:
        try:
            valor = float(input(mensaje))
            if valor <= 0:
                print("❌ Por favor, ingresa un número positivo.")
                continue
            return valor
        except ValueError:
            print("❌ Entrada inválida. Debes ingresar un número.")


def obtener_opcion_menu(opciones_validas):
    """
    Solicita una opción válida del menú.
    
    Args:
        opciones_validas (list): Lista de opciones válidas.
    
    Returns:
        str: Opción elegida por el usuario.
    """
    while True:
        opcion = input("\n📋 Selecciona una opción: ").strip()
        if opcion in opciones_validas:
            return opcion
        print(f"❌ Opción inválida. Elige entre: {', '.join(opciones_validas)}")


# ==================== FUNCIONES DE GESTIÓN ====================

def registrar_ingreso(datos):
    """
    Registra un nuevo ingreso en el sistema.
    
    Args:
        datos (dict): Estructura de datos del programa.
    """
    print("\n" + "="*50)
    print("💰 REGISTRAR INGRESO")
    print("="*50)
    
    descripcion = input("Descripción del ingreso: ").strip()
    if not descripcion:
        print("❌ La descripción no puede estar vacía.")
        return
    
    monto = obtener_numero_positivo("Monto ($): ")
    
    ingreso = {
        "descripcion": descripcion,
        "monto": monto,
        "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    datos["ingresos"].append(ingreso)
    print(f"✅ Ingreso registrado exitosamente: ${monto:.2f}")


def registrar_gasto(datos):
    """
    Registra un nuevo gasto en el sistema.
    
    Args:
        datos (dict): Estructura de datos del programa.
    """
    print("\n" + "="*50)
    print("💸 REGISTRAR GASTO")
    print("="*50)
    
    descripcion = input("Descripción del gasto: ").strip()
    if not descripcion:
        print("❌ La descripción no puede estar vacía.")
        return
    
    monto = obtener_numero_positivo("Monto ($): ")
    
    gasto = {
        "descripcion": descripcion,
        "monto": monto,
        "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    datos["gastos"].append(gasto)
    print(f"✅ Gasto registrado exitosamente: ${monto:.2f}")


def calcular_total_ingresos(datos):
    """
    Calcula el total de ingresos registrados.
    
    Args:
        datos (dict): Estructura de datos del programa.
    
    Returns:
        float: Total de ingresos.
    """
    return sum(ingreso["monto"] for ingreso in datos["ingresos"])


def calcular_total_gastos(datos):
    """
    Calcula el total de gastos registrados.
    
    Args:
        datos (dict): Estructura de datos del programa.
    
    Returns:
        float: Total de gastos.
    """
    return sum(gasto["monto"] for gasto in datos["gastos"])


def calcular_saldo(datos):
    """
    Calcula el saldo disponible (ingresos - gastos).
    
    Args:
        datos (dict): Estructura de datos del programa.
    
    Returns:
        float: Saldo disponible.
    """
    return calcular_total_ingresos(datos) - calcular_total_gastos(datos)


def mostrar_saldo(datos):
    """
    Muestra el saldo disponible de forma visual.
    
    Args:
        datos (dict): Estructura de datos del programa.
    """
    saldo = calcular_saldo(datos)
    
    print("\n" + "="*50)
    print("💼 SALDO DISPONIBLE")
    print("="*50)
    
    if saldo >= 0:
        print(f"✅ Saldo: ${saldo:.2f}")
    else:
        print(f"⚠️  Saldo: ${saldo:.2f} (¡Deuda!)")


def mostrar_totales(datos):
    """
    Muestra los totales de ingresos y gastos.
    
    Args:
        datos (dict): Estructura de datos del programa.
    """
    total_ingresos = calcular_total_ingresos(datos)
    total_gastos = calcular_total_gastos(datos)
    
    print("\n" + "="*50)
    print("📊 RESUMEN DE TOTALES")
    print("="*50)
    print(f"💰 Total de ingresos: ${total_ingresos:.2f}")
    print(f"💸 Total de gastos:   ${total_gastos:.2f}")
    print("-"*50)
    print(f"💼 Saldo:             ${total_ingresos - total_gastos:.2f}")


def calcular_porcentaje_ahorro(datos):
    """
    Calcula el porcentaje de ahorro respecto a los ingresos.
    
    Args:
        datos (dict): Estructura de datos del programa.
    
    Returns:
        float: Porcentaje de ahorro (0-100).
    """
    total_ingresos = calcular_total_ingresos(datos)
    
    if total_ingresos == 0:
        return 0.0
    
    saldo = calcular_saldo(datos)
    porcentaje = (saldo / total_ingresos) * 100
    return max(0, porcentaje)  # No permitir porcentajes negativos en cálculo


def mostrar_porcentaje_ahorro(datos):
    """
    Muestra el porcentaje de ahorro de forma visual.
    
    Args:
        datos (dict): Estructura de datos del programa.
    """
    total_ingresos = calcular_total_ingresos(datos)
    
    if total_ingresos == 0:
        print("\n" + "="*50)
        print("📈 PORCENTAJE DE AHORRO")
        print("="*50)
        print("ℹ️  No hay ingresos registrados aún.")
        return
    
    porcentaje = calcular_porcentaje_ahorro(datos)
    
    print("\n" + "="*50)
    print("📈 PORCENTAJE DE AHORRO")
    print("="*50)
    print(f"📊 Porcentaje: {porcentaje:.2f}%")
    
    # Mostrar barra visual
    barras = int(porcentaje / 5)
    barra_visual = "█" * barras + "░" * (20 - barras)
    print(f"   [{barra_visual}]")


def establecer_meta_ahorro(datos):
    """
    Permite al usuario establecer una meta de ahorro.
    
    Args:
        datos (dict): Estructura de datos del programa.
    """
    print("\n" + "="*50)
    print("🎯 ESTABLECER META DE AHORRO")
    print("="*50)
    
    meta = obtener_numero_positivo("Ingresa tu meta de ahorro ($): ")
    datos["meta_ahorro"] = meta
    print(f"✅ Meta de ahorro establecida: ${meta:.2f}")


def mostrar_progreso_meta(datos):
    """
    Muestra el progreso hacia la meta de ahorro.
    
    Args:
        datos (dict): Estructura de datos del programa.
    """
    print("\n" + "="*50)
    print("🎯 PROGRESO HACIA LA META")
    print("="*50)
    
    meta = datos["meta_ahorro"]
    
    if meta == 0:
        print("⚠️  No has establecido una meta de ahorro aún.")
        return
    
    saldo = calcular_saldo(datos)
    progreso = (saldo / meta) * 100
    
    print(f"Meta: ${meta:.2f}")
    print(f"Ahorrado: ${saldo:.2f}")
    print(f"Falta: ${max(0, meta - saldo):.2f}")
    print(f"Progreso: {min(progreso, 100):.2f}%")
    
    # Mostrar barra visual de progreso
    barras = int(min(progreso, 100) / 5)
    barra_visual = "█" * barras + "░" * (20 - barras)
    print(f"   [{barra_visual}]")
    
    if saldo >= meta:
        print("🎉 ¡Felicidades! ¡Has alcanzado tu meta de ahorro!")


def mostrar_historial_ingresos(datos):
    """
    Muestra el historial de ingresos registrados.
    
    Args:
        datos (dict): Estructura de datos del programa.
    """
    print("\n" + "="*50)
    print("💰 HISTORIAL DE INGRESOS")
    print("="*50)
    
    if not datos["ingresos"]:
        print("ℹ️  No hay ingresos registrados.")
        return
    
    print(f"{'#':<4} {'Descripción':<20} {'Monto':<12} {'Fecha':<20}")
    print("-"*56)
    
    for i, ingreso in enumerate(datos["ingresos"], 1):
        print(f"{i:<4} {ingreso['descripcion']:<20} "
              f"${ingreso['monto']:<11.2f} {ingreso['fecha']:<20}")


def mostrar_historial_gastos(datos):
    """
    Muestra el historial de gastos registrados.
    
    Args:
        datos (dict): Estructura de datos del programa.
    """
    print("\n" + "="*50)
    print("💸 HISTORIAL DE GASTOS")
    print("="*50)
    
    if not datos["gastos"]:
        print("ℹ️  No hay gastos registrados.")
        return
    
    print(f"{'#':<4} {'Descripción':<20} {'Monto':<12} {'Fecha':<20}")
    print("-"*56)
    
    for i, gasto in enumerate(datos["gastos"], 1):
        print(f"{i:<4} {gasto['descripcion']:<20} "
              f"${gasto['monto']:<11.2f} {gasto['fecha']:<20}")


# ==================== FUNCIONES DE MENÚ ====================

def mostrar_menu_principal():
    """
    Muestra el menú principal con opciones disponibles.
    """
    print("\n" + "╔" + "═"*48 + "╗")
    print("║" + " "*10 + "💰 CALCULADORA DE AHORROS 💰" + " "*10 + "║")
    print("╠" + "═"*48 + "╣")
    print("║  1️⃣  - Registrar ingreso                        ║")
    print("║  2️⃣  - Registrar gasto                          ║")
    print("║  3️⃣  - Mostrar saldo disponible                ║")
    print("║  4️⃣  - Ver totales de ingresos y gastos        ║")
    print("║  5️⃣  - Calcular porcentaje de ahorro           ║")
    print("║  6️⃣  - Establecer meta de ahorro               ║")
    print("║  7️⃣  - Ver progreso hacia la meta              ║")
    print("║  8️⃣  - Ver historial de ingresos               ║")
    print("║  9️⃣  - Ver historial de gastos                 ║")
    print("║  🔟  - Ver resumen completo                    ║")
    print("║  ❌  - Salir del programa                       ║")
    print("╚" + "═"*48 + "╝")


def mostrar_resumen_completo(datos):
    """
    Muestra un resumen completo de la situación financiera.
    
    Args:
        datos (dict): Estructura de datos del programa.
    """
    print("\n" + "╔" + "═"*48 + "╗")
    print("║" + " "*12 + "📊 RESUMEN COMPLETO 📊" + " "*12 + "║")
    print("╚" + "═"*48 + "╝")
    
    total_ingresos = calcular_total_ingresos(datos)
    total_gastos = calcular_total_gastos(datos)
    saldo = calcular_saldo(datos)
    porcentaje = calcular_porcentaje_ahorro(datos)
    meta = datos["meta_ahorro"]
    
    print(f"\n{'='*50}")
    print(f"{'Ingresos totales:':<30} ${total_ingresos:>15.2f}")
    print(f"{'Gastos totales:':<30} ${total_gastos:>15.2f}")
    print(f"{'Saldo actual:':<30} ${saldo:>15.2f}")
    print(f"{'Porcentaje de ahorro:':<30} {porcentaje:>14.2f}%")
    print(f"{'Meta de ahorro:':<30} ${meta:>15.2f}")
    
    if meta > 0:
        falta = max(0, meta - saldo)
        progreso = (saldo / meta) * 100
        print(f"{'Falta para la meta:':<30} ${falta:>15.2f}")
        print(f"{'Progreso hacia meta:':<30} {min(progreso, 100):>14.2f}%")
    
    print(f"{'Cantidad de ingresos:':<30} {len(datos['ingresos']):>16}")
    print(f"{'Cantidad de gastos:':<30} {len(datos['gastos']):>16}")
    print(f"{'='*50}\n")


def procesar_opcion(opcion, datos):
    """
    Procesa la opción seleccionada por el usuario.
    
    Args:
        opcion (str): Opción seleccionada del menú.
        datos (dict): Estructura de datos del programa.
    
    Returns:
        bool: False si el usuario elige salir, True en otro caso.
    """
    if opcion == "1":
        registrar_ingreso(datos)
    elif opcion == "2":
        registrar_gasto(datos)
    elif opcion == "3":
        mostrar_saldo(datos)
    elif opcion == "4":
        mostrar_totales(datos)
    elif opcion == "5":
        mostrar_porcentaje_ahorro(datos)
    elif opcion == "6":
        establecer_meta_ahorro(datos)
    elif opcion == "7":
        mostrar_progreso_meta(datos)
    elif opcion == "8":
        mostrar_historial_ingresos(datos)
    elif opcion == "9":
        mostrar_historial_gastos(datos)
    elif opcion == "10":
        mostrar_resumen_completo(datos)
    elif opcion == "0":
        return False
    
    return True


# ==================== FUNCIÓN PRINCIPAL ====================

def main():
    """
    Función principal que ejecuta el programa.
    """
    print("\n" + "╔" + "═"*48 + "╗")
    print("║" + " "*8 + "Bienvenido a la Calculadora de Ahorros" + " "*2 + "║")
    print("╚" + "═"*48 + "╝")
    
    # Cargar datos existentes
    datos = cargar_datos()
    print("\n✅ Datos cargados exitosamente.")
    
    # Bucle principal del programa
    while True:
        mostrar_menu_principal()
        
        opcion = obtener_opcion_menu(["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "0"])
        
        if not procesar_opcion(opcion, datos):
            break
        
        # Guardar datos después de cada operación
        if guardar_datos(datos):
            print("💾 Datos guardados automáticamente.")
    
    # Guardar datos finales al salir
    print("\n" + "="*50)
    print("👋 ¡Gracias por usar la Calculadora de Ahorros!")
    print("="*50)
    
    if guardar_datos(datos):
        print("💾 Datos guardados exitosamente.")
    
    print("✅ Programa finalizado.\n")


# Ejecutar el programa
if __name__ == "__main__":
    main()
