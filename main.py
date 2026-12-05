def fazer_pergunta(pergunta, resposta_correta):
    while True:
        chute = input(pergunta + "\nYour answer: ").strip().lower()
        if chute == resposta_correta.lower():
            print("Correct!\n")
            break
        else:
            print("Wrong! Try Again.\n")

fazer_pergunta("1. What is 67 x 56 x 76", "285152")
fazer_pergunta("2. And what is the irregular verb in the sentence: Joaquín went to the park", "went")
fazer_pergunta("3. What is Brazil capital city?", "Brasilia")

print("Congrats! you finished the quiz!")
