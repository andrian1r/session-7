import random

Hangman = r"""
 _
| |
| |__   __ _ _ __   __ _ _ __ ___   __ _ _ __
| '_ \ / ' | ' \ / ' | ' ' _ \ / ' | ' \
| | | | (| | | | | (| | | | | | | (_| | | | |
|| ||\,|| ||\, || || ||\,|| |_|
                    __/ |
                   |_/
"""


stages = [
r"""
 ____
|/   |
|
|
|
|
|
|_____
""",
r"""
 ____
|/   |
|   (_)
|
|
|
|
|_____
""",
r"""
 ____
|/   |
|   (_)
|    |
|    |
|
|
|_____
""",
r"""
 ____
|/   |
|   (_)
|   \|
|    |
|
|
|_____
""",
r"""
 ____
|/   |
|   (_)
|   \|/
|    |
|   /
|
|_____
""",
r"""
 ____
|/   |
|   (_)
|   \|/
|    |
|   / \
|
|_____
"""
]
while True :

    print(Hangman)
    hati = 0

    list_kata = ["dinding" , "ac" , "pintu" , "papan tulis"]
    pilih_kata = random.choice(list_kata)
    print(pilih_kata)

    place_horder = ""
    jumlah_huruf = len(pilih_kata)
    for posisi in range(jumlah_huruf):
        place_horder += "_"

    print(place_horder)

    game_over = False
    huruf_benar = []


    while not game_over:
        menebak = input("tebak huruf ini").lower()


        display = ""
        for huruf in pilih_kata:
            if huruf == menebak:
                display += huruf
                huruf_benar.append(menebak)
            elif huruf in huruf_benar:
                display += huruf
            else:
                display+= "_"
        print(display)

        if menebak not in pilih_kata:
            hati += 1
            if hati == 5:
                game_over = True
                print("you lose")

        if "_" not in display:
            game_over = True
            print("kamu menang")
        print(stages[hati])

    ulang = input("\nMau main lagi? (y/n): ").lower()
    if ulang != "y":
        print("terima kasih sudah bermain ☺️👋")
        break
