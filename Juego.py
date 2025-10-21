"""
Juego Piedra, Papel o Tijera desarrollado por Marian.

Este programa permite al usuario jugar contra la computadora.
Incluye lógica para elegir opciones, mostrar emojis, determinar el ganador y repetir rondas.
"""

import random
import time

# Lista de opciones disponibles en el juego
opciones = ["piedra", "papel", "tijera"]

# Diccionario que asocia cada opción con su emoji correspondiente
emojis = {
    "piedra": "🪨",
    "papel": "📄",
    "tijera": "✂️"
}

# Mensaje de bienvenida e ingreso del nombre del jugador
print("🎮 ¡Bienvenido al juego Piedra, Papel o Tijera!")
nombre = input("¿Cuál es tu nombre, valiente jugadora? 👉 ")

# Bucle principal del juego
while True:
    """
    Ejecuta una ronda del juego Piedra, Papel o Tijera.
    Muestra las opciones disponibles, solicita la elección del jugador,
    genera una opción aleatoria para la computadora, determina el resultado
    y pregunta si se desea jugar otra ronda.
    """

    print("\nElige tu arma secreta:")
    for opcion in opciones:
        print(f"- {opcion.capitalize()} {emojis[opcion]}")

    jugador = input("Tu elección: ").lower()
    if jugador not in opciones:
        print("❌ Opción inválida. Intenta de nuevo.")
        continue

    print("🤖 La computadora está pensando...")
    time.sleep(1)
    computadora = random.choice(opciones)
    print(f"🧠 La computadora eligió: {computadora.capitalize()} {emojis[computadora]}")

    # Determinación del resultado
    if jugador == computadora:
        print("😐 ¡Empate! Ambos eligieron lo mismo.")
    elif (jugador == "piedra" and computadora == "tijera") or \
         (jugador == "papel" and computadora == "piedra") or \
         (jugador == "tijera" and computadora == "papel"):
        print(f"🎉 ¡Ganaste, {nombre}! {emojis[jugador]} vence a {emojis[computadora]}")
    else:
        print(f"💀 Perdiste, {nombre}... {emojis[computadora]} vence a {emojis[jugador]}")

    # Pregunta para continuar o finalizar el juego
    otra = input("\n¿Quieres jugar otra ronda? (s/n): ").lower()
    if otra != "s":
        print("👋 ¡Gracias por jugar! Vuelve cuando quieras.")
        break