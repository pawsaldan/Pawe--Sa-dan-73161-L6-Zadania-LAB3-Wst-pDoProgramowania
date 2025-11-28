tekst="Python jest super"
lista=list(tekst)
print(f"Pierwszy znak: {lista[0]}")
print(f"Ostatni znak: {lista[-1]}")
codwa=[]
cotrzy=[]
oddo=[]
oodp=[]
l=len(tekst)
for i in range(0,l, 2):
    codwa.append(lista[i])
print(f"Co drugi znak: {codwa}")
for i in range(1,l, 3):
    cotrzy.append(lista[i])
print(f"Co trzeci znak: {cotrzy}")
for i in range(10,l):
    oddo.append(lista[i])
print(f"Od dziesiątego do ostatniego znaku: {oddo}")
for i in range(0,l):
    l -= 1
    oodp.append(lista[l])
print(f"Od ostatniego do pierwszego znaku: {oodp}")
