import pandas as pd
from collections import Counter

print("=== LOG ANALYZER ===")

# wczytanie pliku
with open("log.txt", "r") as f:
    lines = f.readlines()

# wyciąganie portów (tylko liczby)
ports = []
for line in lines:
    line = line.strip()
    if line.isdigit():
        ports.append(int(line))

# sprawdzenie czy są dane
if not ports:
    print("Brak danych do analizy.")
    exit()

# tworzenie DataFrame
df = pd.DataFrame(ports, columns=["port"])

# statystyki
total_ports = len(df)
unique_ports = df["port"].nunique()
most_common = Counter(ports).most_common(5)

print("\n--- STATYSTYKI ---")
print(f"Liczba otwartych portów: {total_ports}")
print(f"Liczba unikalnych portów: {unique_ports}")

print("\nNajczęściej występujące porty:")
for port, count in most_common:
    print(f"Port {port}: {count} razy")

# zapis raportu
with open("report.txt", "w") as f:
    f.write("=== RAPORT ANALIZY LOGÓW ===\n\n")
    f.write(f"Liczba otwartych portów: {total_ports}\n")
    f.write(f"Liczba unikalnych portów: {unique_ports}\n\n")
    
    f.write("Najczęstsze porty:\n")
    for port, count in most_common:
        f.write(f"Port {port}: {count} razy\n")

print("\nRaport zapisany do pliku report.txt")