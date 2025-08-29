import time  # pro pauzy a timing

# ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# Základní funkce: Pauzy a měření času
# ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# Příklad 1: Jednoduchá pauza
print("Začátek...")
time.sleep(2)  # Pauza 2 sekundy
print("Konec pauzy!")

# Příklad 2: Měření času provedení
start_time = time.time()  # Zaznamenej aktuální čas
time.sleep(1)  # Pauza 1 sekunda
end_time = time.time()  # Zaznamenej konec
print(f"Čas provedení: {end_time - start_time} sekund")

# Příklad 3: Nekonečný loop s pauzami
while True:  # Nekonečný loop - zastav ručně (Ctrl+C)
    print("Tik...")
    time.sleep(0.5)  # Pauza 0.5 sekundy
    break  # Zde jen pro test - v reálu odeber


#Úkoly pro tebe:
#Úkol 1: Uprav skript tak, aby pauza byla náhodná (použij import random a time.sleep(random.uniform(1, 3))). Spusť a sleduj výstup.
#Úkol 2: Vytvoř loop, který počítají sekundy (každou sekundu vypíše "Sekunda X") po dobu 10 sekund. Použij time.time() pro kontrolu.
#Úkol 3: Přidej do loopu podmínku, která zastaví loop po 5 sekundách (bez použití break – použij měření času).