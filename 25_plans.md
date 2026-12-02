# Ievade
1. Pajautāt spēlētājam viņa vārdu un saglabāt to mainīgajā.
2. Pajautāt spēlētājam ievadīt jebkuru skaitli. 
# Apstrāde
3. Pieskaitīt ievadītajam skaitlim +5.
# Izvade
4. Uzrunāt spēlētāju vārdā.
5. Paziņot spēlētājam aprēķināto rezultātu.

| Mainīgā vārds | Datu tips | Ko glabā | 
| :--- | :--- | :--- | 
| speletaja_vards | str | Spēlētāja ievadīto vārdu | 
| speletaja_skaitlis | int | Speletāja ievadīto skaitli |
| rezultats | int | Aprēķināto rezultātu | 
rezultats = speletaja_skaitlis + 5
* **No input() nāk:** speletaja_vards un speletaja_skaitlis (jo tos ievada spēlētājs)
* **Tiek izrēķināts:** rezultats (jo programma to aprēķina pēc formulas)
# Testa vērtības
* **Mazs komplekts:** ja speletaja_skaitlis = 2, tad rezultats = 7
* **Vidējs komplekts:** ja speletaja_skaitlis = 10, tad rezultats = 15
* **Liels komplekts:** ja speletaja_skaitlis = 100, tad rezultats = 105

# Secinājums 
Formulu vērts pārbaudīt pirms programmas rakstīšanas, lai laikus redzētu, vai pieļautas iespējamās matemātiskās vai loģikas kļūdas.