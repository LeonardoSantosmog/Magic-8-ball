# Magic 8 Ball - Simulador de Respostas
import random

respostas = [
    "Yes - definitely.",
    "It is decidedly so.",
    "Without a doubt.",
    "Reply hazy, try again.",
    "Ask again later.",
    "Better not tell you now.",
    "My sources say no.",
    "Outlook not so good.",
    "Very doubtful."
]

questao = input("Digite sua questao: ")
Magic = random.choice(respostas)

print(f"Pergunta: {questao}")
print(f"Magic 8 Ball: {Magic}")