#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Calculadora simple en Python
Permite realizar operaciones matemáticas básicas
"""

def sumar(a, b):
    """Suma dos números"""
    return a + b

def restar(a, b):
    """Resta dos números"""
    return a - b

def multiplicar(a, b):
    """Multiplica dos números"""
    return a * b

def dividir(a, b):
    """Divide dos números"""
    if b == 0:
        return "Error: No se puede dividir entre cero"
    return a / b

def potencia(a, b):
    """Calcula a elevado a b"""
    return a ** b

def raiz_cuadrada(a):
    """Calcula la raíz cuadrada"""
    if a < 0:
        return "Error: No se puede calcular la raíz cuadrada de un número negativo"
    return a ** 0.5

def mostrar_menu():
    """Muestra el menú de opciones"""
    print("\n" + "="*40)
    print("         CALCULADORA EN PYTHON")
    print("="*40)
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Potencia")
    print("6. Raíz Cuadrada")
    print("7. Salir")
    print("="*40)

def obtener_numero(mensaje):
    """Solicita un número al usuario y valida la entrada"""
    while True:
        try:
            numero = float(input(mensaje))
            return numero
        except ValueError:
            print("Error: Por favor ingresa un número válido")

def calculadora():
    """Función principal de la calculadora"""
    while True:
        mostrar_menu()
        opcion = input("Selecciona una operación (1-7): ").strip()
        
        if opcion == "7":
            print("\n¡Hasta luego! Gracias por usar la calculadora.")
            break
        
        if opcion in ["1", "2", "3", "4", "5"]:
            num1 = obtener_numero("Ingresa el primer número: ")
            num2 = obtener_numero("Ingresa el segundo número: ")
            
            if opcion == "1":
                resultado = sumar(num1, num2)
                print(f"\n{num1} + {num2} = {resultado}")
            
            elif opcion == "2":
                resultado = restar(num1, num2)
                print(f"\n{num1} - {num2} = {resultado}")
            
            elif opcion == "3":
                resultado = multiplicar(num1, num2)
                print(f"\n{num1} × {num2} = {resultado}")
            
            elif opcion == "4":
                resultado = dividir(num1, num2)
                print(f"\n{num1} ÷ {num2} = {resultado}")
            
            elif opcion == "5":
                resultado = potencia(num1, num2)
                print(f"\n{num1} ^ {num2} = {resultado}")
        
        elif opcion == "6":
            num = obtener_numero("Ingresa un número: ")
            resultado = raiz_cuadrada(num)
            print(f"\n√{num} = {resultado}")
        
        else:
            print("Opción no válida. Por favor selecciona una opción del 1 al 7.")

if __name__ == "__main__":
    calculadora()
