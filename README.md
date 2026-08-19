# 💭 Motivational Terminal

Um pequeno projeto desenvolvido em **Python** que exibe automaticamente uma frase motivacional sempre que o terminal é aberto.

O projeto consome uma API de frases, realiza a tradução para português e apresenta a mensagem de acordo com o horário do dia.

> ☀️ Uma pequena mensagem para começar o dia.
> 🌙 Uma pequena mensagem para terminar o dia.

---

## ✨ Funcionalidades

* 🎲 Busca frases aleatórias através de uma API
* 🌎 Tradução automática das frases para português
* 👤 Exibição do autor da frase
* 🕐 Mensagem personalizada de acordo com o horário

  * Bom dia
  * Boa tarde
  * Boa noite

* 🛡️ Mensagem alternativa caso a API esteja indisponível
* ⚡ Execução automática ao iniciar o PowerShell
* 💻 Funcionamento diretamente no terminal

---

## 🖥️ Exemplo

Ao abrir o terminal, o programa apresenta algo semelhante a:

```text
--------------------------------------------------

Boa tarde! Aqui está sua frase do dia:

Frase do Momento:

"A única maneira de fazer um excelente trabalho
é amar o que você faz."

- Steve Jobs

--------------------------------------------------
```

---

## 🛠️ Tecnologias utilizadas

* **Python 3.13**
* **Requests** — consumo da API
* **Deep Translator** — tradução automática
* **Datetime** — identificação do horário atual
* **PowerShell** — execução automática do programa

---

## 📁 Estrutura do projeto

```text
Motivational-Terminal/
│
├── frase.py
└── README.md
```

---

## 🚀 Instalação

### 1. Clone o repositório

```bash
git clone https://github.com/SEU-USUARIO/Motivational-Terminal.git
```

Entre na pasta:

```bash
cd Motivational-Terminal
```

### 2. Instale as dependências

```bash
pip install requests deep-translator
```

---

## ▶️ Executando manualmente

Para executar o programa:

```bash
python frase.py
```

A aplicação fará uma requisição para a API, obterá uma frase e exibirá o resultado no terminal.

---

## ⚙️ Execução automática

Para que o programa seja executado automaticamente sempre que o PowerShell for aberto, é necessário adicioná-lo ao **PowerShell Profile**.

Primeiro, descubra o caminho do seu Profile:

```powershell
$PROFILE
```

Caso o arquivo ainda não exista:

```powershell
New-Item -Path $PROFILE -Type File -Force
```

Depois abra o arquivo:

```powershell
notepad $PROFILE
```

Adicione o comando para executar o projeto:

```powershell
& "C:\Users\Notebook\OneDrive\Imagens\Documentos\Portfólio\Bot de frases no Terminal\main.py"
```

Por exemplo:

```powershell
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$OutputEncoding = [System.Text.Encoding]::UTF8
chcp 65001 > $null

python "C:\Users\Notebook\OneDrive\Imagens\Documentos\Portfólio\Bot de frases no Terminal\main.py"
```

Importante, na hora de salvar o arquivo, salve com UTF8 com BOM, para evitar erros.

Após salvar o arquivo, sempre que uma nova sessão do PowerShell for iniciada, o programa será executado automaticamente.

---

## 🔄 Como funciona

O funcionamento do projeto pode ser resumido da seguinte forma:

```text
┌─────────────────────┐
│   Abrir Terminal    │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ PowerShell Profile  │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│      Python         │
│      frase.py       │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│        API          │
│   Frase aleatória   │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│     Tradução        │
│      EN → PT        │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│    💭 Terminal      │
│                     │
│  Frase + Autor      │
└─────────────────────┘
```

---

## 🧠 Tratamento de erros

O projeto possui um mecanismo de fallback para situações em que a API não esteja disponível.

Caso a requisição falhe, uma mensagem local é utilizada:

```python
return (
    "Continue avançando, mesmo que devagar.",
    "Mensagem local"
)
```

Dessa forma, o programa continua funcionando mesmo sem acesso à API.

---

## 🎯 Objetivo do projeto

O projeto foi desenvolvido como uma forma de praticar conceitos de:

* Consumo de APIs REST
* Requisições HTTP
* Manipulação de JSON
* Tratamento de exceções
* Tradução utilizando serviços externos
* Automação do ambiente Windows
* Integração entre Python e PowerShell

Além disso, o projeto surgiu de uma ideia simples:

> **Por que não começar o dia com uma boa frase toda vez que abrir o terminal?**

---

## 📜 Licença

Este projeto está disponível sob a licença **MIT**.

Sinta-se livre para utilizar, modificar e aprimorar o projeto.

---

## 👨‍💻 Autor

Desenvolvido por **Nicolas de Pontes**.

Se você gostou do projeto, considere deixar uma ⭐ no repositório!

---

**Feito com Python 🐍 e um pouco de motivação 💭**
