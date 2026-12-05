def fazer_pergunta(pergunta, resposta_correta):
    while True:
        chute = input(pergunta + "\nYour answer: ").strip().lower()
        if chute == resposta_correta.lower():
            print("Correct!\n")
            break
        else:
            print("Wrong! Try Again.\n")

# --- LEVEL 1 ---
print("=== LEVEL 1 ===")
fazer_pergunta("1. What is 67 x 56 x 76?", "285152")
fazer_pergunta("2. What is the irregular verb in the sentence: Joaquín went to the park", "went")
fazer_pergunta("3. What is Brazil's capital city?", "Brasilia")

print("Congrats! You finished Level 1!")
continuar_lvl2 = input("Do you want to try Level 2? (y/n): ").strip().lower()

if continuar_lvl2 == "y":
    # --- LEVEL 2 ---
    print("\n=== LEVEL 2 ===")
    fazer_pergunta("1. What is the chemical symbol for Tungsten?", "W")
    fazer_pergunta("2. In what year did the Berlin Wall fall?", "1989")
    fazer_pergunta("3. What is the square root of 144 multiplied by 3?", "36")

    print("Awesome! You finished Level 2!")
    continuar_lvl3 = input("Do you want to try Level 3 (Extreme)? (y/n): ").strip().lower()

    if continuar_lvl3 == "y":
        # --- LEVEL 3 ---
        print("\n=== LEVEL 3 (EXTREME) ===")
        fazer_pergunta("1. What is the derivative of x^3? (format: 3x^2)", "3x^2")
        fazer_pergunta("2. Which planet in our solar system has the most moons?", "Saturn")
        fazer_pergunta("3. What is the longest river in Asia?", "Yangtze")

        print("UNBELIEVABLE! You finished Level 3!")
        continuar_lvl4 = input("Do you dare to try Level 4 (IMPOSSIBLE)? (y/n): ").strip().lower()

        if continuar_lvl4 == "y":
            # --- LEVEL 4 ---
            print("\n=== LEVEL 4 (IMPOSSIBLE) ===")
            fazer_pergunta("1. What is the only prime number that is even?", "2")
            fazer_pergunta("2. In what year was the Treaty of Westphalia signed?", "1648")
            fazer_pergunta("3. What is the powerhouse of the cell?", "mitochondria")

            print("LEGENDARY! You beat Level 4!")
            continuar_lvl5 = input("Do you want to face the final challenge: Level 5 (GOD MODE)? (y/n): ").strip().lower()

            if continuar_lvl5 == "y":
                # --- LEVEL 5 (GOD MODE) ---
                print("\n=== LEVEL 5 (GOD MODE) ===")
                fazer_pergunta("1. What is the value of 5! (5 factorial)?", "120")
                fazer_pergunta("2. Which element has the atomic number 79?", "Gold")
                fazer_pergunta("3. Who wrote the novel '1984'?", "George Orwell")
                print("SUPREME VICTORY! You beat ALL 5 LEVELS!")
            else:
                print("Game over. Thanks for playing!")
        else:
            print("Game over. Thanks for playing!")
    else:
        print("Game over. Thanks for playing!")
else:
    print("Game over. Thanks for playing!")
