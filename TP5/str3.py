<<<<<<< Updated upstream
phrase_biomed=input("Enter a biomedical related phrase: ")
print("Phrase en majuscules :", phrase_biomed.upper())
print("Phrase en minuscules :", phrase_biomed.lower())
print("Nombre de caractères :", len(phrase_biomed))
print("Nombre de mots :", len(phrase_biomed.split()))
voyelles = "aeiouAEIOU"
print("Nombre de voyelles :", sum(1 for c in phrase_biomed if c in voyelles))
print("Mots du phrase :")
for mot in phrase_biomed.split():
    print(f"  {mot}")
mots = phrase_biomed.split()
if mots:
    print("Le mot le plus long :", max(mots, key=len))
else:
    print("La phrase est vide.")
=======
phrase_biomed=input("Enter a biomedical related phrase: ")
print("Phrase en majuscules :", phrase_biomed.upper())
print("Phrase en minuscules :", phrase_biomed.lower())
print("Nombre de caractères :", len(phrase_biomed))
print("Nombre de mots :", len(phrase_biomed.split()))
voyelles = "aeiouAEIOU"
print("Nombre de voyelles :", sum(1 for c in phrase_biomed if c in voyelles))
print("Mots du phrase :")
for mot in phrase_biomed.split():
    print(f"  {mot}")
mots = phrase_biomed.split()
if mots:
    print("Le mot le plus long :", max(mots, key=len))
else:
    print("La phrase est vide.")
>>>>>>> Stashed changes
