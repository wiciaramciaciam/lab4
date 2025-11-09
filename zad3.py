imie= input("Podaj imie: ")
print("Witaj", imie)

wiek= input("Podaj wiek: ")
print("Twój wiek to: ", wiek)

nazwisko= input("Podaj nazwisko: ")
inicjaly = imie[0].upper() + nazwisko[0].upper()
print("Inicjały:", inicjaly)

łancuch = input("Podaj łańcuch: ")
print(łancuch * 5)

łancuch2 = input("Podaj drugi łańcuch: ")
łancuch3 = łancuch + łancuch2
print("Połączone łańcuchy: ", łancuch3)

polowa1 = len(łancuch2) // 2
polowa2 = len(łancuch3) // 2
nowy_lancuch = łancuch2[:polowa1] + łancuch3[polowa2:]
print("Nowy łańcuch z połówek:", nowy_lancuch)