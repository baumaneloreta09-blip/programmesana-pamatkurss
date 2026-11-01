vards = input("Vārds: ")
hp = int(input("Dzīvības punkti: "))
jauda = float(input("Uzbrukuma jauda: "))
bojajums = hp * jauda
print (vards)
print(hp)
print(bojajums)
# secinājums:  Bīstamāk ir ievadīt burtus (piem, "abc"), jo programma gaida skaitli. Saņemot tekstu avarē ar kļūdu Value Error, jo nspēj tekstu pārvērst par skaitli (float).