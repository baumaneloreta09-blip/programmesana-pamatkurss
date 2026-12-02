""" Loreta Baumane 2.12.2026 Spēles mērķis: Noskaidrot, kurš spēlētājs uzvarēs skaitļu duelī, aprēķinot to pēc īpašas formulas."""

vards = input("Ievadi varoņa vārdu: ")
speks = int(input("Uzbrukuma spēks: "))
veiksme = float(input("Veiksmes koeficients: "))

rezultats = (speks ** 2) * veiksme + 10

print(f" {vards} duelī iegūst {rezultats:.1f} punktus!")
# Formulas jēga -  Aprēķināt spēlētāja punktu skaitu ņemot vērā gan uzbrukuma spēku, gan veiskmes koeficientu.