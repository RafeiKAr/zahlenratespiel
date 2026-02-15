
import random

def generate_num():
    return random.randint(1, 10)


def get_user_num(i):
    while True:
        try:
            user_num = 0
            user_num = int(input(f"\nVersuche {i}:\nBitte geben Sie eine Zahl zwischen 1 und 10 ein: "))

            while int(user_num) <= 0 or int(user_num) > 10:
                user_num = int(input("\nVorsichtige:\nBitte eine Gültige zwischen 1 und 10: "))

            #user_num = int(input("\nBitte geben Sie eine Zahl zwischen 1 und 10 ein: "))
            return user_num
        except ValueError:
            print("\nBitte geben Sie eine gültige Zahl!")


def check_number(num, user_num):
    return num == user_num

def main():
    geheimzahl = generate_num()
    number = get_user_num()

    if check_number(geheimzahl, number):
        print(f"Toll, Sie haben gewonen, meine Zahl war auch {pin}")

    else:
        print(f"\nVesuchen Sie noch einmals, bitte!")

if __name__ == "__main__":

    status = True
    while status:

        ziel = generate_num()
        print("\n\nWir staten das Spiel:\nIch habe eine Nummer genommen!")

        i = 1
        while i < 4:
            raten = get_user_num(i)
            if check_number(ziel, raten):
                print("####################################################################################")
                print(f"################  Hurra, Sie haben gewonnen,meine Zahl war: {ziel}  ##################")
                print("####################################################################################")
                print("\n\n\n")
                status = 2
                break

            else:
                i += 1
                print(f"falsch!!!!")

        if i > 3 and ziel != raten:
            print("\n####################################################################################")
            print(f"######## Schade, Sie haben verloren!    Meine Zahl war: {ziel}  #######################")
            print("####################################################################################\n")
            status = 1

        if status == 2 or status == 1:
            frage = str(input("Möchten Sie noch einmals spielen? J oder N: ")).lower()

            while frage != 'n' and frage != 'j':
                frage = str(input("Noch einmals spielen? J oder N: ")).lower()

            if frage == 'n':
                status = False
                print("\n\n\n")
                break
