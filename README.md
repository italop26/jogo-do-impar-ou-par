# 🎲 Jogo do Par ou Ímpar

Jogo clássico de **Par ou Ímpar** em Python, disputado contra o computador. Escolha par ou ímpar, aposte um número e veja se você consegue vencer o PC em uma sequência de rodadas!

---

## 🚀 Como executar

**Pré-requisito:** Python 3.x instalado.

```bash
python jogo_par_impar.py
```

---

## 🕹️ Como jogar

1. Informe se quer jogar com **Par** ou **Ímpar** digitando `P` ou `I`.
2. Escolha um **número** de 1 a 10.
3. O computador sorteia automaticamente um número.
4. A soma dos dois números determina o resultado:
   - **Par** → quem escolheu `P` ganha.
   - **Ímpar** → quem escolheu `I` ganha.
5. Se **você ganhar**, a rodada continua e o contador de vitórias aumenta.
6. Se o **computador ganhar**, o jogo termina e exibe sua sequência de vitórias.

---

## 📋 Exemplo de partida

```
Jogo do par ou impar
Par ou impar? [I] ou [P] P
Escolha um numero: 3
7 + 3 = 10
Você ganhou!

Par ou impar? [I] ou [P] I
Escolha um numero: 4
6 + 4 = 10
Computador ganhou!

foram 1 vitorias consecutivas
Fim do jogo
```

---

## 📁 Estrutura do projeto

```
jogo_par_impar.py   # Arquivo principal do jogo
README.md           # Este arquivo
```

---

## 🛠️ Tecnologias

- **Python 3.x**
- Módulo `random` (biblioteca padrão)

---

## 📌 Observações

- O jogo registra apenas **vitórias consecutivas** — ao perder, o placar zera.
- As entradas são tratadas com `.upper().strip()`, então `p`, `P`, `i` e `I` são aceitos.
