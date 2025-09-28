# 🎱 Magic 8 Ball - Simulador de Respostas

Este é um projeto simples em Python que simula o clássico brinquedo **Magic 8 Ball**, usado para responder perguntas com respostas aleatórias e misteriosas.

## 🎯 Objetivo

Praticar listas, entrada de dados e uso do módulo `random` em Python para gerar respostas aleatórias a perguntas feitas pelo usuário.

---

## 🚀 Como usar

1. Certifique-se de ter o **Python 3** instalado.
2. Baixe ou clone este repositório:

```bash
git clone https://github.com/LeonardoSantosmog/seu-repositorio.git
```

3. Execute o script no terminal:

```bash
python magic8ball.py
```

4. Digite qualquer pergunta para receber uma resposta mágica da 8 Ball.

---

## 🔮 Exemplos de respostas possíveis

- Yes – definitely.  
- It is decidedly so.  
- Without a doubt.  
- Reply hazy, try again.  
- Ask again later.  
- Better not tell you now.  
- My sources say no.  
- Outlook not so good.  
- Very doubtful.

---

## 🧾 Código-fonte

```python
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
```

---

## 💬 Exemplo de uso

```bash
Digite sua questao: Vou passar na prova?
Pergunta: Vou passar na prova?
Magic 8 Ball: Ask again later.
```

---

## 📄 Licença

Este projeto é livre para uso pessoal e educacional.

---

## 👨‍💻 Autor

Desenvolvido por [Leonardo Santos](https://github.com/LeonardoSantosmog) ✨
