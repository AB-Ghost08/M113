<<<<<<< Updated upstream
rapport = """Patient : AhmedExamen : ECGFrequence cardiaque : 78Resultat : Normal""" 
print("Rapport complet :", rapport)
nombre_caracteres = len(rapport)
print("Nombre de caractères :", nombre_caracteres)
nombre_ecg = rapport.count("ECG")
print("Nombre de fois où 'ECG' apparaît :", nombre_ecg)
if "Normal" in rapport:
    print("Le rapport contient le mot 'Normal'.")
else:
    print("Le rapport ne contient pas le mot 'Normal'.")
rapport_modifie = rapport.replace("Normal", "À vérifier")
print("Rapport modifié :", rapport_modifie)
lignes = rapport.splitlines()
print("Lignes du rapport :")
for ligne in lignes:
    print(f"  {ligne}")
=======
rapport = """Patient : AhmedExamen : ECGFrequence cardiaque : 78Resultat : Normal""" 
print("Rapport complet :", rapport)
nombre_caracteres = len(rapport)
print("Nombre de caractères :", nombre_caracteres)
nombre_ecg = rapport.count("ECG")
print("Nombre de fois où 'ECG' apparaît :", nombre_ecg)
if "Normal" in rapport:
    print("Le rapport contient le mot 'Normal'.")
else:
    print("Le rapport ne contient pas le mot 'Normal'.")
rapport_modifie = rapport.replace("Normal", "À vérifier")
print("Rapport modifié :", rapport_modifie)
lignes = rapport.splitlines()
print("Lignes du rapport :")
for ligne in lignes:
    print(f"  {ligne}")
>>>>>>> Stashed changes
