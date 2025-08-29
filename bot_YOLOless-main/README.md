 #  Template Matching v OpenCV – „Najdi jehlu v kupce sena“

Tento projekt demonstruje použití techniky **template matching** v OpenCV – tedy hledání menšího obrázku (šablony) uvnitř většího obrázku. Typické použití: detekce objektů, ikon nebo herních prvků. (Spíše určeno pro statické objekty)

---

##  Jak to funguje

1. Načtou se dva obrázky:
   - `haystack_img` – větší obrázek, kde hledáme (kupka sena)
   - `needle_img` – menší obrázek, co hledáme (jehla)

2. Pomocí OpenCV funkce `cv.matchTemplate` porovnáme šablonu s každou možnou pozicí ve větším obrázku.

3. Výsledkem je matice podobnosti s hodnotami mezi -1 a 1.

4. Pomocí `np.where` najdeme místa, kde je podobnost vyšší než nastavený `threshold`.

5. Na všech nalezených pozicích vykreslíme modrý obdélník kolem nalezeného objektu.

---

##  Použité knihovny

- [OpenCV](https://opencv.org/)
- [NumPy](https://numpy.org/)

---

##  Ukázkový kód (zjednodušený)
```python
import cv2 as cv
import numpy as np

haystack_img = cv.imread("albion_farm.jpg", cv.IMREAD_UNCHANGED)
needle_img = cv.imread("cabbage.jpg", cv.IMREAD_UNCHANGED)

result = cv.matchTemplate(haystack_img, needle_img, cv.TM_CCOEFF_NORMED)

threshold = 0.49
locations = np.where(result >= threshold)
locations = list(zip(*locations[::-1]))

for loc in locations:
    top_left = loc
    bottom_right = (top_left[0] + needle_img.shape[1], top_left[1] + needle_img.shape[0])
    cv.rectangle(haystack_img, top_left, bottom_right, (255, 0, 0), 1, cv.LINE_4)

cv.imshow("matches", haystack_img)
cv.waitKey(0)
```

---

##  Klíčové poznámky

- `cv.TM_CCOEFF_NORMED` – metoda porovnání šablony (normalizovaná korelace).
- `threshold` – čím vyšší, tím přesnější shoda (max. 1).
- `locations = list(zip(*locations[::-1]))` – nutné pro převod souřadnic z NumPy (y, x) do OpenCV formátu (x, y).
- `cv.rectangle` – kreslí obdélník kolem nalezených pozic.

---

##  Příklad použití

Nahraďte obrázky `albion_farm.jpg` a `cabbage.jpg` vlastními pro testování.

---

##  Budoucí rozšíření

- Podpora více šablon najednou
- Přidání GUI nebo drag&drop rozhraní
- Uložení výsledného obrázku
- Detekce více výskytů stejného objektu s filtrováním překryvů

---

##  Autor Slavic Paladin / Adrian Purtik

Projekt vytvořen pro výukové účely. Klidně forkni, uprav nebo přidej své nápady.

---

## Licence

MIT License

