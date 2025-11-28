paliwo = 100
paliwo_zuzyte_na_s = 10
czas = 0
pozpaliwo=paliwo

while pozpaliwo>0:
    pozpaliwo=pozpaliwo-paliwo_zuzyte_na_s
    czas+=1
    print(f"Pozostałe paliwo: {pozpaliwo} l")
    print(f"Czas lotu: {czas} s")
else:
    print(f"Koniec lotu, lot trwał {czas} sekund")
