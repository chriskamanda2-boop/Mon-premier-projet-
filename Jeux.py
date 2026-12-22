import random

secret = random.randint(1, 10)
print("J'ai choisi un nombre entre 1 et 10, devine !")

for essai in range(3):
    devine = int(input("Ton nombre : "))
    if devine == secret:
        print("Bravo, tu as gagné !")
        break
    else:
        print("Raté, essaie encore !")

print("Le nombre secret était", secret)
