import random
import time
import os

# Colores para la terminal usando secuencias de escape ANSI
COLOR_GREEN = '\033[92m'
COLOR_YELLOW = '\033[93m'
COLOR_RED = '\033[91m'
COLOR_BLUE = '\033[94m'
COLOR_MAGENTA = '\033[95m'
COLOR_CYAN = '\033[96m'
COLOR_BROWN = '\033[33m'
COLOR_RESET = '\033[0m'

def clear_screen():
    """Limpia la pantalla de la terminal."""
    os.system('cls' if os.name == 'nt' else 'clear')

def dibujar_pino(altura=15):
    """
    Dibuja un pino de Navidad decorado con regalos en la base.

    Args:
        altura (int): La altura de la copa del árbol (sin contar la estrella y el tronco).
    """
    print("\n" * 2) # Espacio al inicio

    # 1. La estrella en la punta
    espacios_estrella = ' ' * (altura)
    print(f"{espacios_estrella}{COLOR_YELLOW}⭐{COLOR_RESET}")

    # 2. La copa del árbol
    colores_adornos = [COLOR_RED, COLOR_BLUE, COLOR_MAGENTA, COLOR_CYAN]
    for i in range(altura):
        espacios = ' ' * (altura - i - 1)
        
        # Construir la fila de hojas con adornos
        hojas = ''
        for _ in range(2 * i + 1):
            # 1 de cada 5 caracteres es un adorno
            if random.randint(1, 5) == 1:
                hojas += random.choice(colores_adornos) + 'o' + COLOR_GREEN
            else:
                hojas += '*'
        
        print(f"{espacios}{COLOR_GREEN}{hojas}{COLOR_RESET}")

    # 3. El tronco del árbol
    ancho_tronco = 3
    altura_tronco = 2
    espacios_tronco = ' ' * (altura - 1)
    for _ in range(altura_tronco):
        print(f"{espacios_tronco}{COLOR_BROWN}| |{COLOR_RESET}")

    # 4. Los regalos
    base_ancho = 2 * altura + 1
    regalos = [
        f"{COLOR_RED}[_] {COLOR_RESET}",
        f"{COLOR_BLUE}[_] {COLOR_RESET}",
        f"{COLOR_MAGENTA}[_] {COLOR_RESET}"
    ]
    random.shuffle(regalos)
    linea_regalos = "".join(regalos)
    
    # Centrar los regalos bajo el árbol
    espacios_regalos = ' ' * ((base_ancho - len(linea_regalos) + 6) // 2)
    print(espacios_regalos + linea_regalos)
    
    print("\n" * 1) # Espacio al final

def animacion_luces(altura=15, duracion_segundos=10):
    """Anima el árbol de Navidad cambiando los adornos."""
    tiempo_final = time.time() + duracion_segundos
    while time.time() < tiempo_final:
        clear_screen()
        print(f"{COLOR_YELLOW}¡Feliz Navidad ALEJANDRA!{COLOR_RESET}".center(altura * 2 + 2))
        dibujar_pino(altura)
        time.sleep(0.5) # Pausa entre cada "parpadeo"

# --- Ejecución Principal ---
if __name__ == "__main__":
    try:
        # Puedes cambiar la altura del pino aquí
        altura_del_pino = 15
        
        # Elige si quieres una animación o un dibujo estático
        # Opción 1: Animación con luces parpadeantes
        animacion_luces(altura=altura_del_pino, duracion_segundos=20)
        
        # Opción 2: Dibujar un solo árbol estático (descomenta la siguiente línea y comenta la anterior)
        # print(f"{COLOR_YELLOW}¡Feliz Navidad!{COLOR_RESET}".center(altura_del_pino * 2 + 2))
        # dibujar_pino(altura=altura_del_pino)

    except KeyboardInterrupt:
        print("\n¡Animación detenida! Adiós.")
        clear_screen()


