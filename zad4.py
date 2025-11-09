zdanie = input("Podaj zdanie: ")
litery= ''.join([litera.lower() for litera in zdanie if litera.isalpha()])
sortowane_litery = ''.join(sorted(litery))
print("kolejność alfabetycznaL: ", sortowane_litery)
alfabet= set("abcdefghijklmnoprstuwxyz")
uzyte_litery= set(litery)
nie_uzyte_litery= alfabet - uzyte_litery
print("Nie ma liter: ", nie_uzyte_litery)