import random


def main():
    nombre_secret = random.randint(1, 20)
    print("Je pense à un nombre entre 1 et 20. Essaie de le deviner !")

    tentatives = 0
    while True:
        try:
            choix = int(input("\nTon choix : "))
        except ValueError:
            print("Entre un nombre valide !")
            continue

        tentatives += 1

        if choix < nombre_secret:
            print("Trop bas ! Essaie plus haut.")
        elif choix > nombre_secret:
            print("Trop haut ! Essaie plus bas.")
        else:
            print(f"Bravo ! Tu as trouvé {nombre_secret} en {tentatives} tentative(s) !")
            break


if __name__ == "__main__":
    main()
