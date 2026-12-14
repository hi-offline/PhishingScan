# 🛡️ Detector de Phishing

Um programa desenvolvido em Python para identificar características suspeitas em URLs e mensagens, estimando o nível de risco de possíveis tentativas de phishing.

## 📌 Sobre o projeto

O projeto tem como objetivo desenvolver um detector de phishing baseado em análise heurística. O sistema recebe links diretamente ou extrai URLs de mensagens fornecidas pelo usuário, aplicando critérios de avaliação para calcular uma pontuação de risco.

A análise é centralizada em um único processador, permitindo que diferentes formas de entrada utilizem os mesmos critérios de avaliação.

## ⚙️ Funcionalidades

O programa possui um menu interativo com três opções:

**1. Escanear link**

Permite inserir diretamente uma URL para análise.

**2. Escanear mensagem**

Recebe uma mensagem de texto com múltiplas linhas, identifica o primeiro link encontrado e realiza sua análise.

Para finalizar a inserção da mensagem, basta digitar `-y` em uma linha separada.

**3. Sair**

Encerra a execução do programa.

## 🔍 Critérios de análise

O sistema utiliza oito critérios heurísticos para estimar o nível de risco de uma URL:

| Critério | Pontuação |
|---|---:|
| Utilização de HTTP sem HTTPS | 15 pontos |
| Presença de endereço IP direto | 25 pontos |
| Presença de palavras suspeitas | 15 pontos |
| URL com mais de 75 caracteres | 10 pontos |
| Utilização de encurtadores de URL | 15 pontos |
| Presença do caractere `@` | 25 pontos |
| Excesso de caracteres especiais | 15 pontos |
| Excesso de números | 10 pontos |

A pontuação é acumulada conforme os critérios identificados, sendo limitada a 100 pontos.

## 📊 Classificação de risco

Após a análise, o programa apresenta uma pontuação percentual e classifica o resultado em cinco níveis:

| Pontuação | Classificação |
|---|---|
| 0–19 | Muito baixo |
| 20–39 | Baixo |
| 40–59 | Moderado |
| 60–79 | Alto |
| 80–100 | Crítico |

## 💻 Tecnologias utilizadas

- Python 3
- Estruturas condicionais (`if`, `elif` e `else`)
- Estruturas de repetição (`while` e `for`)
- Manipulação de strings
- Listas
- Variáveis e operadores aritméticos
- Análise heurística de URLs

## ▶️ Como executar

1. Instale o Python 3.
2. Clone este repositório:

   ```bash
   git clone URL_DO_REPOSITORIO
   ```

3. Entre na pasta do projeto:

   ```bash
   cd NOME_DO_PROJETO
   ```

4. Execute o programa:

   ```bash
   python main.py
   ```

## 📚 Documento do trabalho

O documento com a descrição e a documentação do trabalho está disponível no Google Docs:

[📄 Acessar documento do trabalho](https://docs.google.com/document/d/1T91F0t6HCIxqf3srgRCgPpp-OV40Zk2NexZeFlWScIk/edit)

## ⚠️ Limitações

Este projeto utiliza análise heurística, ou seja, identifica características frequentemente associadas a URLs suspeitas.

Uma pontuação elevada não comprova que um link seja malicioso, assim como uma pontuação baixa não garante sua segurança.

O programa não consulta bancos de dados externos de ameaças nem verifica diretamente o conteúdo dos sites.

## 👥 Desenvolvimento

Projeto desenvolvido em colaboração, com divisão de tarefas entre os integrantes da equipe.

## 📄 Licença

Este projeto foi desenvolvido para fins educacionais e de aprendizado em programação e segurança da informação.