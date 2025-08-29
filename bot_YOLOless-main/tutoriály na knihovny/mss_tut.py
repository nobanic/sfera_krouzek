from mss import mss  # pro rychlé zachytávání obrazovky (rychlejší než pyautogui)
import numpy as np  # Pro převod na array (pro další zpracování)
#import cv2  # Pro zpracování obrazu (volitelně na uložení screenshotu)
# ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# Základní funkce: Zachytávání obrazovky
# ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# Nastavení oblasti zachytávání (např. celá obrazovka)
monitor = {"top": 0, "left": 0, "width": 1920, "height": 1080}  # Přizpůsob tvému rozlišení

with mss() as sct:  # Inicializace screenshot toolu
    # Příklad 1: Jednoduchý screenshot
    screenshot = sct.grab(monitor)  # Zachyť oblast
    img_array = np.array(screenshot)  # Převeď na numpy array
    print("Screenshot zachycen! Rozměry:", img_array.shape)
    #cv2.imwrite("screenshot.png", img_array)  # uloží do souboru

    # Příklad 3: Loop pro kontinuální zachytávání
    for i in range(3):  # Zachyť 3x
        screenshot = sct.grab(monitor)
        print(f"Zachyceno {i+1}. screenshot.")