# 📚 Chatbot de Busca de Livros

Um chatbot inteligente construído com **Rasa Open Source** e interface web em **Streamlit**, capaz de buscar livros por título, autor ou assunto em tempo real através da [Open Library API](https://openlibrary.org/developers/api).

---

## ✨ Funcionalidades

- 🔍 **Busca por título** — encontra livros pelo nome da obra
- 👤 **Busca por autor** — lista obras de um determinado escritor
- 🏷️ **Busca por assunto** — filtra livros por gênero ou tema (ex: terror, romance, fantasia)
- 💬 **Interface de chat** — UI interativa via Streamlit no navegador
- 🧠 **NLU com Rasa** — reconhecimento de intenções e entidades em português

---

## 🛠️ Tecnologias

| Tecnologia | Uso |
|---|---|
| [Rasa Open Source](https://rasa.com/) | Motor de NLU e gerenciamento de diálogo |
| [Streamlit](https://streamlit.io/) | Interface web do chat |
| [Open Library API](https://openlibrary.org/developers/api) | Fonte de dados dos livros |
| Python 3.10+ | Linguagem principal |

---

## 📁 Estrutura do Projeto

```
chat_biblioteca/
├── actions/
│   └── actions.py          # Custom actions (busca na Open Library API)
├── data/
│   ├── nlu.yml             # Exemplos de treinamento de intenções e entidades
│   ├── stories.yml         # Histórias de diálogo
│   └── rules.yml           # Regras de conversação
├── domain.yml              # Intenções, entidades, slots e respostas
├── config.yml              # Pipeline de NLU e políticas
├── endpoints.yml           # Configuração do servidor de actions
├── app.py                  # Interface web com Streamlit
└── README.md
```

---

## ⚙️ Pré-requisitos

- Python 3.10 ou superior
- pip

---

## 🚀 Como Rodar

### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/bookbot.git
cd bookbot
```

### 2. Crie um ambiente virtual e instale as dependências

```bash
python -m venv venv
source venv/bin/activate        # Linux/macOS
venv\Scripts\activate           # Windows

pip install rasa
pip install streamlit requests
```

### 3. Treine o modelo Rasa

```bash
rasa train
```

### 4. Inicie os 3 serviços (em terminais separados)

**Terminal 1 — Servidor Rasa:**
```bash
rasa shell "*"
```

**Terminal 2 — Servidor de Actions:**
```bash
rasa run actions
```

**Terminal 3 — Interface Streamlit:**
```bash
streamlit run app.py
```

### 5. Acesse no navegador

```
http://localhost:8501
```

---

## 💬 Exemplos de Uso

| Você digita | O bot faz |
|---|---|
| `quero um livro chamado 1984` | Busca por título "1984" |
| `livros do Machado de Assis` | Busca obras do autor |
| `procure por terror` | Busca livros do gênero terror |
| `tem algo de ficção científica?` | Busca livros de ficção científica |

---

## 🔌 API Utilizada

Este projeto consome a **Open Library Search API** (gratuita, sem necessidade de chave):

```
GET https://openlibrary.org/search.json?title={titulo}
GET https://openlibrary.org/search.json?author={autor}
GET https://openlibrary.org/search.json?subject={assunto}
```
