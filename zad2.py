imiona= ["Tytus","Romek","Atomek","Bolek"]
imiona.sort()
print(imiona)

imiona.append("Paweł")
imiona.append("Rysiu")
print(imiona)

ostatnia_osoba= imiona.pop()
print("Ostatnia osoba: ", ostatnia_osoba)

imiona.insert(3,"Lolek")
print(imiona)

imiona.reverse()
imiona= imiona*2
print("Po zdublowaniua i odwórceniu: ", imiona)