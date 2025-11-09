stopnie = (
    "Szeregowy",
    "Kapral",
    "Sierżancie",
    "Porucznik",
    "Kapitan",
    "Major",
    "Pułkownik",
)
ilosc_stopnii = len(stopnie)
print(ilosc_stopnii)

Major_index = stopnie.index("Major")
print(Major_index)

Pułkownik_wstepowanie = "Pułkownik" in stopnie
print(Pułkownik_wstepowanie)