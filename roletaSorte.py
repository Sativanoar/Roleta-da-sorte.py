import random
import time


def girar_roleta():
    emojis = ["🍒", "🍋", "🔔", "⭐", "💎", "7️⃣"]

    print("\n--- 🎰 SORTEANDO... 🎰 ---")

    # Efeito visual de giro
    for _ in range(10):
        print(f"  [ {random.choice(emojis)} | {random.choice(emojis)} | {random.choice(emojis)} ]", end="\r")
        time.sleep(0.1)

    # Resultado final
    resultado = [random.choice(emojis) for _ in range(3)]
    print(f"  [ {resultado[0]} | {resultado[1]} | {resultado[2]} ]")

    # Verificação de vitória
    if resultado[0] == resultado[1] == resultado[2]:
        print("🔥 PARABÉNS! Você ganhou o Jackpot! 🔥\n")
    elif resultado[0] == resultado[1] or resultado[1] == resultado[2] or resultado[0] == resultado[2]:
        print("✨ Quase lá! Dois iguais! ✨\n")
    else:
        print("💸 Não foi dessa vez. Tente de novo!\n")


# Loop para jogar
while True:
    jogar = input("Pressione ENTER para girar a roleta (ou 's' para sair): ").lower()
    if jogar == 's':
        print("Obrigado por jogar! 👋")
        break
    girar_roleta()




