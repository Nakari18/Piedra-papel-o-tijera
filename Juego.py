import random
import time

# Opciones del juego
opciones = ["piedra", "papel", "tijera"]
emojis = {"piedra": "🪨", "papel": "📄", "tijera": "✂️"}

# Mensaje de bienvenida
print("🎮 ¡Bienvenido al juego Piedra, Papel o Tijera!")
nombre = input("¿Cuál es tu nombre, valiente jugadora? 👉 ")

# Bucle principal
while True:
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

    # Resultado
    if jugador == computadora:
        print("😐 ¡Empate! Ambos eligieron lo mismo.")
    elif (jugador == "piedra" and computadora == "tijera") or \
         (jugador == "papel" and computadora == "piedra") or \
         (jugador == "tijera" and computadora == "papel"):
        print(f"🎉 ¡Ganaste, {nombre}! {emojis[jugador]} vence a {emojis[computadora]}")
    else:
        print(f"💀 Perdiste, {nombre}... {emojis[computadora]} vence a {emojis[jugador]}")

    # ¿Jugar otra vez?
    otra = input("\n¿Quieres jugar otra ronda? (s/n): ").lower()
    if otra != "s":
        print("👋 ¡Gracias por jugar! Vuelve cuando quieras.")
        break