import random

print("Bienvenue dans le LUDO !")
input("Appuie sur Entrée pour lancer le dé...")

de = random.randint(1, 6)
print("Tu as fait :", de)

if de == 6:
    print("Bravo ! Tu as fait 6, tu sors un pion !")
else:
    print("Tu avances de", de, "cases !")
