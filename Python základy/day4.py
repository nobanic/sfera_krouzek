import random  

print("Vítej v hangmanovi")


word_list = ["notebook", "sklenice", "motherboard"]


random_word = random.choice(word_list)


game_word = list("_" * len(random_word))


lifes = 6

print("Náhodné slovo bylo vybráno.")
print("Máš 6 pokusů uhádnout toto slovo.")
print("Slovo obsahuje", len(random_word), "písmen.")


while "_" in game_word and lifes > 0:
    print("\nSoučasný stav:", "".join(game_word))
    print(f"Zbývá ti {lifes} pokusů.")

   
    user_guess = input("Napiš písmeno, které by mohlo toto náhodné slovo obsahovat: ").lower()

    
    if user_guess in random_word:
        print(f"Písmeno {user_guess} je správně!")

        
        for index, char in enumerate(random_word):
            if char == user_guess:
                game_word[index] = user_guess
    else:
        print(f"Písmeno {user_guess} ve slově není.")
        lifes -= 1  


if "_" not in game_word:
    print("Gratulujeme, uhádli jste celé slovo:", "".join(game_word))
else:
    print("Prohráli jste. Slovo bylo:", random_word)
