import random

secret = random.randint(1, 10)
print("J'ai choisi un nombre entre 1 et 10, devine !")

devine = int(input("Ton nombre : "))

if devine == secret:
    print("BRAVO ! Tu as trouvé ! 🎉")
else:
    print(f"Dommage, c'était {secret}. Essaie encore !")
