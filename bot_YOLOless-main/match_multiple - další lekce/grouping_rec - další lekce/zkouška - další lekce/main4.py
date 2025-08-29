import cv2 as cv  # image processing
import numpy as np  # práce se souřadnicemi a automatizací
from mss import mss  # pro rychlé zachytávání obrazovky (rychlejší než pyautogui)
from pynput.mouse import Controller, Button  # pro ovládání myši
import time  # pro pauzy a timing

# ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# Nastavení
# ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# Definuj needle images (objekty k detekci) - přidej více, pokud chceš detekovat více věcí
needle_images = [
    cv.imread("cabbage.jpg", cv.IMREAD_UNCHANGED),  # první objekt (např. zelí)
    cv.imread("purple_cabbage.jpg", cv.IMREAD_UNCHANGED),  # příklad druhého objektu (fialové zelí, uprav podle potřeby)
    # Přidej další: cv.imread("jiny_objekt.jpg", cv.IMREAD_UNCHANGED),
]

# Threshold pro detekci (uprav podle potřeby)
threshold = 0.47  # Hodnota mezi 0 a 1, vyšší = přísnější shoda

# Rozměry obrazovky k zachytávání (uprav podle tvé hry/okna) - např. celá obrazovka
monitor = {"top": 0, "left": 0, "width": 1920, "height": 1080}  # Přizpůsob tvému rozlišení

# Myš controller
mouse = Controller()

# Funkce pro výpočet vzdálenosti mezi body (pro nejbližší detekci)
def distance(point1, point2):
    return np.sqrt((point1[0] - point2[0])**2 + (point1[1] - point2[1])**2)

# ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# Hlavní loop pro detekci a klikání
# ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
with mss() as sct:  # Inicializace screenshot toolu
    last_clicked_pos = None  # Poslední kliknutá pozice (pro kontrolu, jestli zmizela)
    while True:  # Nekonečný loop - zastav ručně (např. Ctrl+C)
        # Zachyť obrazovku
        screenshot = sct.grab(monitor)
        haystack_img = np.array(screenshot)  # Převeď na numpy array
        haystack_img = cv.cvtColor(haystack_img, cv.COLOR_RGBA2RGB)  # Převeď na RGB (mss vrací BGRA)

        all_detections = []  # Seznam všech detekcí napříč needles

        # Pro každou needle proveď detekci
        for needle_img in needle_images:
            if needle_img is None:
                print("Chyba: Needle image se nenačetla!")
                continue

            result = cv.matchTemplate(haystack_img, needle_img, cv.TM_CCOEFF_NORMED)
            locations = np.where(result >= threshold)
            locations = list(zip(*locations[::-1]))  # Převeď na list (x, y)

            rectangles = []
            for loc in locations:
                rect = [int(loc[0]), int(loc[1]), needle_img.shape[1], needle_img.shape[0]]
                rectangles.append(rect)
                rectangles.append(rect)  # Duplikace pro groupRectangles

            rectangles, _ = cv.groupRectangles(rectangles, 1, 0.2)

            # Přidej detekce do celkového seznamu (střed obdélníku pro klikání)
            for (x, y, w, h) in rectangles:
                center_x = x + w // 2
                center_y = y + h // 2
                all_detections.append((center_x, center_y))

        if all_detections:
            print(f"Nalezeno {len(all_detections)} detekcí.")

            # Pokud máme poslední kliknutou pozici, zkontroluj, jestli ještě existuje
            if last_clicked_pos:
                # Najdi, jestli je poslední pozice stále v detekcích (s malou tolerancí)
                found = False
                for pos in all_detections:
                    if distance(last_clicked_pos, pos) < 10:  # Tolerance 10 pixelů
                        found = True
                        break
                if not found:
                    print("Původní detekce zmizela - přecházím na nejbližší.")
                    last_clicked_pos = None  # Reset, najdeme novou

            # Pokud nemáme aktuální pozici, vyber nejbližší k předchozí (nebo první, pokud žádná předchozí)
            if not last_clicked_pos:
                if last_clicked_pos is None:
                    # Pokud žádná předchozí, vezmi první (nebo uprav na nejbližší k středu obrazovky atp.)
                    last_clicked_pos = all_detections[0]
                else:
                    # Najdi nejbližší k poslední kliknuté
                    all_detections.sort(key=lambda pos: distance(last_clicked_pos, pos))
                    last_clicked_pos = all_detections[0]

            # Klikni na vybranou pozici
            mouse.position = last_clicked_pos
            mouse.click(Button.left)
            print(f"Kliknuto na {last_clicked_pos}")

            # Pauza mezi akcemi (uprav podle potřeby, aby to nebylo příliš rychlé)
            time.sleep(1)  # 1 sekunda pauza

        else:
            print("Žádné detekce nalezeny.")
            last_clicked_pos = None  # Reset, pokud nic není
            time.sleep(0.5)  # Pauza při neúspěchu

        # Pro debug: Ukázat obrazovku s obdélníky (volitelné, zpomalí to)
        # cv.imshow("Screen", haystack_img)
        # if cv.waitKey(1) & 0xFF == ord('q'):  # Stisk 'q' pro ukončení
        #     break

cv.destroyAllWindows()