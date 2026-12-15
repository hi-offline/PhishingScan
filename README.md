# 🛡️ PhishingScan

## 📚 DOCUMENTAÇÃO DO TRABALHO

**Acesse o documento completo do projeto:**

📄 [CLIQUE AQUI PARA ACESSAR O DOCUMENTO DO TRABALHO](https://docs.google.com/document/d/1T91F0t6HCIxqf3srgRCgPpp-OV40Zk2NexZeFlWScIk/edit)

---

## 1. Identificação da equipe

**Integrantes (ordem alfabética):**

1. Benjamin Coelho da Silva
2. Daniel Portela Santos
3. Everton Murilo Ribeiro Pereira
4. Hiago Fernando Costa dos Santos
5. Lucas Gomes Pereira
6. Vivian Rebeca de Souza Pereira

- **Curso:** Interdisciplinar em Ciência e Tecnologia
- **Instituição:** Universidade Federal do Maranhão (UFMA)

## 2. Descrição do problema

O phishing é uma prática de fraude digital na qual criminosos utilizam mensagens e páginas falsas para enganar usuários e obter informações confidenciais, como senhas, dados bancários e informações pessoais.

Um dos principais meios utilizados nesse tipo de golpe são links maliciosos enviados por e-mail, mensagens de texto e aplicativos de comunicação.

O projeto busca contribuir para a identificação desses riscos, desenvolvendo uma ferramenta capaz de analisar URLs e reconhecer características frequentemente associadas a tentativas de phishing.

## 3. Fundamentos computacionais utilizados

O desenvolvimento do projeto utiliza conceitos fundamentais de programação em Python:

- **Variáveis:** armazenamento de informações, como links, mensagens e pontuações de risco.
- **Estruturas condicionais:** verificação de características suspeitas e tomada de decisões durante a análise.
- **Estruturas de repetição:** processamento de caracteres, análise de mensagens e funcionamento contínuo do menu.
- **Listas:** armazenamento de palavras frequentemente associadas a tentativas de phishing.
- **Manipulação de strings:** leitura, comparação e extração de informações presentes nas URLs e mensagens.
- **Operadores lógicos e relacionais:** combinação de condições e comparação de valores para identificar padrões suspeitos.

## 4. Solução proposta

A solução consiste em um detector de phishing desenvolvido em Python, que analisa links individualmente ou extrai URLs de mensagens fornecidas pelo usuário.

O programa utiliza um sistema heurístico de pontuação para identificar características potencialmente suspeitas. Cada característica encontrada acrescenta pontos ao nível de risco da URL.

Os critérios utilizados são:

| Critério de análise | Pontuação |
|---|---:|
| Utilização de HTTP sem HTTPS | +10 |
| Presença de endereço IP direto | +25 |
| Presença de palavras suspeitas | +10 |
| URL com mais de 75 caracteres | +5 |
| Utilização de encurtadores de URL | +15 |

Ao final da análise, o programa apresenta uma pontuação de risco de 0 a 100 e classifica o resultado em cinco níveis:

| Pontuação | Classificação |
|---|---|
| 0–19 | Muito baixo |
| 20–39 | Baixo |
| 40–59 | Moderado |
| 60–79 | Alto |
| 80–100 | Crítico |

## 5. Protótipo

O protótipo consiste no código-fonte desenvolvido em Python, responsável por realizar a análise heurística de URLs e identificar características potencialmente associadas a tentativas de phishing.

**Repositório oficial do projeto no GitHub:**

🔗 [ACESSE AQUI O CÓDIGO-FONTE DO PHISHINGSCAN](https://github.com/hi-offline/PhishingScan)

## 6. Funcionalidades

- **Escanear link:** permite inserir diretamente uma URL para análise.
- **Escanear mensagem:** permite inserir um texto com várias linhas, identificar o primeiro link presente e analisá-lo.
- **Classificação de risco:** apresenta uma pontuação e uma classificação de acordo com as características encontradas.
- **Menu interativo:** permite escolher entre as funcionalidades ou encerrar o programa.

## 7. Tecnologias utilizadas

- Python 3
- Visual Studio Code
- Git
- GitHub

## 8. Como executar o projeto

Clone o repositório:

```bash
git clone https://github.com/hi-offline/PhishingScan.git
```

Entre na pasta do projeto:

```bash
cd PhishingScan
```

Execute o programa:

```bash
python main.py
```

## 9. Limitações do projeto

O detector utiliza análise heurística, ou seja, identifica características suspeitas previamente definidas. Ele não consulta bancos de dados externos de URLs maliciosas nem verifica diretamente o conteúdo ou a reputação dos sites.

Portanto, uma pontuação baixa não garante que um link seja seguro, assim como uma pontuação elevada não comprova que ele seja malicioso.

## 10. Desenvolvimento

Projeto desenvolvido em equipe como parte de uma atividade acadêmica do curso Interdisciplinar em Ciência e Tecnologia da Universidade Federal do Maranhão, com o objetivo de aplicar fundamentos de programação na construção de uma ferramenta de identificação de possíveis tentativas de phishing.