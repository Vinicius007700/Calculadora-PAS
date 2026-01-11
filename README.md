# 📊 Calculadora PAS (UnB/Cebraspe)

Uma aplicação desktop desenvolvida em Python e Kivy para simular e calcular notas do **PAS (Programa de Avaliação Seriada)** da Universidade de Brasília (UnB), seguindo a lógica de pontuação do CEBRASPE (Cespe).

## 📝 Sobre o Projeto

O cálculo da nota do PAS é conhecido por sua complexidade, envolvendo diferentes pesos, fatores de correção e penalidades para erros. Este projeto visa facilitar essa conta para o estudante, oferecendo uma interface gráfica onde ele pode inserir a quantidade de questões e seus acertos/erros.

A calculadora divide a prova em duas etapas de cálculo, conforme o padrão do exame:
1.  **Parte 1 (Língua Estrangeira):** Valendo 10 pontos.
2.  **Parte 2 (Conhecimentos Gerais):** Valendo 90 pontos.

### Tipos de Questões Suportadas
O algoritmo (`operacoes_pas.py`) considera os quatro tipos clássicos de questões do CEBRASPE:
* **Tipo A:** Julgamento (Certo/Errado). Uma errada anula uma certa.
* **Tipo B:** Cálculo/Numérico.
* **Tipo C:** Múltipla escolha (A, B, C, D).
* **Tipo D:** Discursiva/Aberta.

## 🚀 Tecnologias Utilizadas

* **[Python 3](https://www.python.org/):** Linguagem base do projeto.
* **[Kivy](https://kivy.org/):** Framework para desenvolvimento da Interface Gráfica (GUI) e arquivos `.kv` para estilização.

## 📂 Estrutura do Projeto

* `main.py`: Arquivo principal que gerencia as telas e o ciclo de vida do App.
* `operacoes_pas.py`: Contém a lógica matemática das notas e fórmulas do CEBRASPE.
* `start.kv`, `tela.kv`, `parte1.kv`, `resultados.kv`: Arquivos de layout que definem a aparência de cada tela.

## ⚙️ Como Executar

### Pré-requisitos
Você precisa ter o Python instalado em sua máquina. Em seguida, instale a biblioteca Kivy:

```bash
pip install kivy
python main.py
