from pynput.mouse import Controller, Button  # pro ovládání myši
import time  # Pro pauzy (pro testování)

# ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# Základní funkce: Pohyb a klikání myší
# ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
mouse = Controller()  # Myš controller

# Příklad 1: Pohyb myši na pozici
mouse.position = (100, 100)  # Nastav na (x, y)
print("Myš posunuta na (100, 100)")

# Příklad 2: Kliknutí levým tlačítkem
mouse.click(Button.left)  # Jedno kliknutí
print("Kliknuto levým tlačítkem")

# Příklad 3: Loop pro pohyb a klikání
for i in range(3):  # 3x pohyb a klik
    mouse.position = (200 + i*50, 200)  # Posun o 50 pixelů
    mouse.click(Button.left)
    time.sleep(1)  # Pauza 1 sekunda
    print(f"Kliknuto na {mouse.position}")