# ⚖️ Moroccan Law AI Chatbot

<div align="center">

![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Backend-000000?style=for-the-badge&logo=flask&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-Generative_AI-412991?style=for-the-badge&logo=openai&logoColor=white)
![Pinecone](https://img.shields.io/badge/Pinecone-Vector_DB-00A98F?style=for-the-badge)
![spaCy](https://img.shields.io/badge/spaCy-NLP-09A3D5?style=for-the-badge&logo=spacy&logoColor=white)
![License](https://img.shields.io/badge/License-Apache_2.0-blue?style=for-the-badge)

### Bringing Artificial Intelligence to Moroccan Legal Information

A Retrieval-Augmented Generation (RAG) chatbot designed to make Moroccan legal information more accessible through natural language conversations in French.

[Overview](#-overview) •
[Architecture](#-system-architecture) •
[Installation](#-installation) •
[API](#-api-documentation) •
[Roadmap](#-roadmap)

</div>

---

## 📖 Overview

Navigating legal documents can be challenging, especially for individuals without a legal background. Finding relevant information often requires searching through hundreds of pages of legislation, understanding specialized terminology and identifying the appropriate legal provisions.

**Moroccan Law AI Chatbot** explores how Artificial Intelligence, Natural Language Processing (NLP) and semantic search can simplify access to Moroccan legal information.

The project implements a **Retrieval-Augmented Generation (RAG)** approach that combines a legal knowledge base with a generative language model.

When a user asks a question, the system is designed to retrieve semantically relevant passages from indexed legal documents and provide them to a language model to generate a contextual answer in French.

The project demonstrates how domain-specific AI assistants can be developed using vector databases and existing language models without training a large language model from scratch.

> **Project status — Research prototype**
>
> The document indexing, semantic retrieval and answer generation components are implemented. The current Flask endpoint uses a temporary response for API testing. Full integration and modernization of the external AI dependencies remain in progress.

---

## 🎯 Problem Statement

Traditional legal information systems present several challenges.

- Legal documents are often lengthy and difficult to navigate.
- Users may struggle to identify the appropriate legal terminology.
- Keyword-based searches can miss relevant information expressed using different vocabulary.
- General-purpose language models may generate inaccurate or unsupported legal information.
- Legal information is distributed across multiple documents and domains.

This project investigates these challenges through a combination of:

- Semantic document retrieval
- Vector similarity search
- Context-aware answer generation
- Conversational interaction
- Domain-specific knowledge retrieval

The objective is to allow users to ask legal questions using everyday language while grounding generated responses in relevant legal passages.

---

## ✨ Key Features

### 🔍 Semantic Search

Converts legal text and user questions into numerical vector representations using spaCy.

Semantic search allows the retrieval system to identify related passages even when the question and the original document use different wording.

### 🧠 Retrieval-Augmented Generation

Combines document retrieval with generative AI to produce answers informed by the indexed legal knowledge base.

The pipeline retrieves relevant passages before constructing the language model prompt.

### 🗄️ Vector Database

Uses Pinecone to store document embeddings and perform vector similarity searches.

Each text passage is associated with a unique identifier that maps the retrieved vector back to its original content.

### 💬 Conversational Context

The generation module supports previous conversation messages, allowing the application to incorporate earlier exchanges when constructing a response.

### 🇲🇦 Moroccan Legal Knowledge Base

Includes French-language documents covering several areas of Moroccan law.

### 🇫🇷 French Answer Generation

The language model prompt instructs the assistant to communicate in French and generate answers using the retrieved legal context.

### 📦 Batch Document Indexing

Supports batch insertion of document embeddings into Pinecone, with batches of up to 1,000 vectors in the current implementation.

### 🌐 Flask API

Provides an HTTP endpoint intended to connect the chatbot backend with web applications, mobile applications and other external clients.

---

## 🏗️ System Architecture

The architecture is organized around two main pipelines.

1. **Document ingestion and indexing**, which prepares the legal knowledge base.
2. **Question answering and retrieval**, which processes user questions and generates responses.

```mermaid
flowchart TB

    subgraph Ingestion["Document Ingestion Pipeline"]
        A[Moroccan Legal Documents]
        B[Prepared UTF-8 Text]
        C[Text Chunking]
        D[spaCy Vector Embeddings]

        A -.->|Text preparation| B
        B --> C
        C --> D
    end

    D -->|Vector Upsert| E[(Pinecone Vector Database)]

    subgraph Retrieval["Question Answering Pipeline"]
        F[User Question]
        G[Flask API]
        H[Question Embedding]
        I[Semantic Search]
        J[Top 3 Relevant Passages]
        K[Prompt Construction]
        L[OpenAI Language Model]
        M[Generated Answer in French]

        F --> G
        G -.->|Integration pending| H
        H --> I
        I --> J
        J --> K
        K --> L
        L --> M
    end

    E --> I
    C -->|Original Text Passages| J

    N[Conversation History] --> K

    style E fill:#00A98F,color:#fff
    style L fill:#412991,color:#fff
    style D fill:#09A3D5,color:#fff
    style H fill:#09A3D5,color:#fff
    style M fill:#238636,color:#fff
```

The dotted connections represent preparation or integration steps that are outside the active end-to-end implementation.

---

## ⚙️ How It Works

### 1. Document Preparation

The project contains a collection of Moroccan legal documents in PDF format.

The indexing pipeline reads prepared legal content from `text.txt`, using UTF-8 encoding.

```python
with open("text.txt", "r", encoding="utf8") as f:
    data = f.read()
```

The prepared text serves as the source of the knowledge base used during indexing and retrieval.

Automatic PDF extraction is a potential extension of the current pipeline.

### 2. Text Chunking

Large legal documents are divided into smaller passages to make retrieval more focused.

The current implementation splits text using periods and groups three consecutive segments into a single chunk.

```python
segments = data.split(".")
chunks = []

for i in range(0, len(segments) - 2, 3):
    chunks.append(
        segments[i] + " " +
        segments[i + 1] + " " +
        segments[i + 2]
    )
```

Each chunk is assigned a unique identifier.

| Chunk ID | Content |
|---|---|
| `text0` | First group of text segments |
| `text1` | Second group of text segments |
| `text2` | Third group of text segments |
| `textN` | Remaining indexed passages |

This approach provides a simple foundation for passage-level retrieval.

A future improvement would involve splitting documents according to legal articles, chapters and sections.

### 3. Vector Embeddings

Each text chunk is transformed into a numerical vector using spaCy.

```python
import spacy

nlp = spacy.load("en_core_web_lg")

vector = nlp(chunk).vector
```

These vectors provide numerical representations of the document content and allow the application to compare text using vector similarity.

The original prototype uses the `en_core_web_lg` model. A French-specific or multilingual embedding model is recommended for future versions because the legal corpus is primarily written in French.

### 4. Vector Storage

The generated vectors are uploaded to a Pinecone index.

Each stored record contains an identifier and its corresponding vector representation.

An illustrative record looks like this:

```json
{
  "id": "text125",
  "values": [0.128, -0.024, 0.762, 0.143]
}
```

The vector above is shortened for readability.

The original text passages remain available locally and are retrieved through their identifiers.

### 5. Query Processing

When the retrieval function receives a user question, it converts the question into a vector using the same embedding model.

For example:

```text
Quels sont les droits d'un salarié en cas de licenciement ?
```

The resulting vector is submitted to Pinecone to find semantically related passages.

### 6. Similarity Search

The current implementation retrieves the three closest matches from the vector database.

```python
result = index.query(
    queries=[vector],
    top_k=3
)
```

The returned identifiers are mapped back to the original text chunks.

```python
indexes = [
    int(match["id"].replace("text", ""))
    for match in result["results"][0]["matches"]
]

contexts = [chunks[i] for i in indexes]
```

This produces the context supplied to the language model.

### 7. Prompt Engineering

The application constructs a prompt containing:

- Instructions defining the chatbot's role
- The retrieved legal passages
- Previous conversation messages
- The current user question
- Instructions to respond in French

The objective is to encourage the language model to generate answers grounded in the retrieved documents.

### 8. Response Generation

The generation module sends the constructed prompt to OpenAI and extracts the generated response.

The original prototype uses the legacy OpenAI Completions API with a maximum generation length of 2,000 tokens.

The original language model has been retired, so the generation module requires migration to a supported model and API before use.

---

## 📚 Legal Knowledge Base

The repository contains documents covering several areas of Moroccan legislation.

| Legal Domain | Document |
|---|---|
| Criminal Law | `Droit Criminel.pdf` |
| Commercial Law | `Droit commercial.pdf` |
| Labor Law | `Droit du travail.pdf` |
| Constitutional Law | `La loi constitutionnelle.pdf` |
| Tax Law | `code fiscal.pdf` |
| Family Law | `droit de la famille.pdf` |

The retrieval pipeline operates on the contents of `text.txt`.

The presence of a PDF in the repository does not guarantee that its complete content has been extracted and indexed.

### Example Questions

The system is designed to support questions such as:

#### Labor Law

> Quels sont les droits d'un salarié en cas de licenciement abusif ?

#### Family Law

> Quelles sont les conditions nécessaires pour demander le divorce au Maroc ?

#### Commercial Law

> Quelles sont les obligations juridiques d'un commerçant au Maroc ?

#### Tax Law

> Comment fonctionne l'impôt sur le revenu au Maroc ?

#### Constitutional Law

> Quels sont les droits fondamentaux garantis par la Constitution marocaine ?

These examples illustrate the intended use cases. Answer quality depends on the indexed documents, retrieval quality and language model.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.11 | Backend development and data processing |
| Flask | HTTP API and request handling |
| OpenAI | Natural language generation |
| Pinecone | Vector storage and similarity search |
| spaCy | Natural language processing and embeddings |
| NumPy | Numerical operations and vector manipulation |
| Pandas | Data manipulation utilities |
| PyYAML | Configuration management |
| PDF Documents | Original legal reference materials |

---

## 📂 Project Structure

```text
Moroccan-Law-RAG-Chatbot/
│
├── app.py                    # Flask application and API endpoint
├── main.py                   # Document indexing and RAG pipeline
├── PineCone.py               # Vector database operations
├── chatgpt.py                # Prompt construction and generation
│
├── config.yaml               # Local service configuration
├── requirments.txt           # Original dependency list
├── text.txt                  # Prepared legal text corpus
│
├── docs_pdf/
│   ├── Droit Criminel.pdf
│   ├── Droit commercial.pdf
│   ├── Droit du travail.pdf
│   ├── La loi constitutionnelle.pdf
│   ├── code fiscal.pdf
│   └── droit de la famille.pdf
│
├── helpers/
│   ├── __init__.py
│   ├── date_helper.py
│   ├── file_helper.py
│   ├── string_helper.py
│   └── validation_helper.py
│
├── LICENSE
└── README.md
```

---

## 🚀 Installation

> The following instructions describe the original development environment and the available Flask demonstration. The full RAG pipeline requires updates to its external service integrations.

### Prerequisites

- Python 3.11
- pip
- Git
- Pinecone account for semantic retrieval
- OpenAI API access for answer generation

### 1. Clone the Repository

```bash
git clone https://github.com/Mouniraithammadi/Moroccan-Law-RAG-Chatbot.git

cd Moroccan-Law-RAG-Chatbot
```

### 2. Create a Virtual Environment

#### Linux / macOS

```bash
python3 -m venv venv

source venv/bin/activate
```

#### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### 3. Install Dependencies

For the Flask demonstration:

```bash
python -m pip install flask
```

For the NLP and document processing components:

```bash
python -m pip install spacy numpy pandas pyyaml
```

The original dependency file is named `requirments.txt`.

It contains legacy dependencies and does not include every package imported by the application. The OpenAI and Pinecone integrations should be updated and tested before installing a complete production environment.

### 4. Download the spaCy Model

```bash
python -m spacy download en_core_web_lg
```

Verify that the model is available.

```python
import spacy

nlp = spacy.load("en_core_web_lg")

document = nlp("Moroccan legal information")

print(document.vector.shape)
```

### 5. Configure External Services

The original implementation reads configuration values from `config.yaml`.

Example configuration with placeholders:

```yaml
Pinecone_api_key: "YOUR_PINECONE_API_KEY"
environment: "YOUR_PINECONE_ENVIRONMENT"
index_name: "YOUR_INDEX_NAME"
openai_key: "YOUR_OPENAI_API_KEY"
```

Keep the real configuration file outside version control.

Use environment variables or a secret management service when deploying the application.

### 6. Start the Flask Application

```bash
python app.py
```

The local development server runs at:

```text
http://127.0.0.1:5000
```

The current Flask demonstration can run independently of Pinecone and OpenAI.

---

## 🗃️ Knowledge Base Indexing

The project contains two indexing functions in `main.py`.

### Standard Indexing

```python
from main import start1

count = start1()

print(f"Indexed {count} passages")
```

This function generates embeddings and submits all vectors through a single insertion operation.

### Batch Indexing

```python
from main import start2

count = start2()

print(f"Indexed {count} passages")
```

This function divides vector uploads into batches of up to 1,000 records.

| Property | `start1()` | `start2()` |
|---|---|---|
| Upload strategy | Single request | Multiple batches |
| Batch size | Entire collection | Up to 1,000 vectors |
| Intended use | Small collections | Larger collections |
| Embedding generation | spaCy | spaCy |

Both functions currently generate the complete set of vectors in memory before uploading.

### Indexing Requirements

Before indexing documents:

1. Configure a compatible Pinecone client.
2. Create a Pinecone index with the correct vector dimensions.
3. Prepare the legal knowledge base in `text.txt`.
4. Verify the embedding model configuration.
5. Run the indexing function.

The indexing and retrieval processes must use the same embedding model and consistent text chunk ordering.

Changing `text.txt` or the chunking strategy requires rebuilding the index to maintain correct passage mappings.

---

## 🌐 API Documentation

### POST `/chatbot`

Receives a user question and optional conversation context through a form-encoded HTTP request.

### Request Parameters

| Parameter | Type | Required | Description |
|---|---|---|---|
| `q` | String | Yes | User question |
| `contexts` | String | No | Conversation context supplied by the client |

### Request Example — cURL

```bash
curl --request POST \
  --url http://127.0.0.1:5000/chatbot \
  --data-urlencode "q=Quels sont les droits des salariés au Maroc ?" \
  --data-urlencode "contexts=[]"
```

### Request Example — Python

```python
import requests

url = "http://127.0.0.1:5000/chatbot"

payload = {
    "q": "Quels sont les droits des salariés au Maroc ?",
    "contexts": "[]"
}

response = requests.post(
    url,
    data=payload,
    timeout=30
)

print(response.text)
```

### Request Example — JavaScript

```javascript
const body = new URLSearchParams({
    q: "Quels sont les droits des salariés au Maroc ?",
    contexts: JSON.stringify([])
});

const response = await fetch(
    "http://127.0.0.1:5000/chatbot",
    {
        method: "POST",
        body
    }
);

const answer = await response.text();

console.log(answer);
```

### Current Demonstration Response

```text
you say Quels sont les droits des salariés au Maroc ?
```

The current endpoint returns a temporary echo response and prints the supplied context to the server console.

The RAG function is implemented separately in `main.py` and requires integration with the Flask request handler.

---

## 💬 Conversation Management

The generation module accepts conversation history through the `loadchat` argument.

The original implementation expects a list of dictionaries containing the fields `rol` and `content`.

```python
history = [
    {
        "rol": "user",
        "content": "Je souhaite comprendre le droit du travail."
    },
    {
        "rol": "assistant",
        "content": "Quelle question souhaitez-vous poser ?"
    }
]
```

A subsequent question can be passed to the retrieval function.

```python
from main import getReply

question = "Et concernant les contrats de travail ?"

answer = getReply(question, history)

print(answer)
```

This example describes the interface of the original RAG implementation after its external dependencies have been updated.

Conversation history is supplied by the caller. Persistent conversation storage is not currently implemented.

---

## 🧩 Core Components

### `main.py` — RAG Orchestrator

Coordinates the main document processing and retrieval operations.

| Function | Responsibility |
|---|---|
| `check()` | Processes text using spaCy |
| `start1()` | Generates and uploads embeddings |
| `start2()` | Performs batch vector uploads |
| `getReply()` | Retrieves relevant context and requests an answer |

### `PineCone.py` — Vector Database Layer

Manages communication with the Pinecone vector database.

| Function | Responsibility |
|---|---|
| `put()` | Inserts or updates document vectors |
| `get()` | Retrieves the three nearest vector matches |

### `chatgpt.py` — Generation Layer

Builds the language model prompt using retrieved passages, conversation history and the current question.

| Function | Responsibility |
|---|---|
| `chat()` | Constructs the prompt and generates a response |

### `app.py` — API Layer

Handles HTTP requests through Flask and provides the integration point for external applications.

---

## 📊 Engineering Decisions

### Why Retrieval-Augmented Generation?

Legal information can change over time, and language models may have incomplete knowledge of specialized legislation.

RAG allows legal documents to be updated independently from the underlying generative model.

Potential benefits include:

- Updating knowledge through document reindexing
- Providing domain-specific information
- Reducing dependence on model training knowledge
- Improving the relevance of generated responses
- Enabling future document citations and source verification

### Why a Vector Database?

Vector databases support similarity searches based on numerical representations of text.

This makes them useful for retrieving passages that are semantically related to a question, including passages that use different terminology.

### Why Separate Retrieval and Generation?

Separating these responsibilities makes it possible to independently improve:

- Document preprocessing
- Embedding models
- Vector storage
- Retrieval algorithms
- Prompt engineering
- Language model providers

This modular approach also makes it easier to evaluate retrieval quality separately from answer quality.

---

## ⚠️ Current Limitations

The project represents an early implementation of a domain-specific RAG system.

Several areas require improvement before production deployment.

| Limitation | Proposed Improvement |
|---|---|
| Legacy OpenAI model | Migrate to a supported generation model |
| Legacy Pinecone client | Update vector database integration |
| English embedding model | Adopt French or multilingual embeddings |
| Fixed text chunking | Implement article-aware and token-aware chunking |
| Fixed top-three retrieval | Introduce configurable retrieval parameters |
| No relevance threshold | Reject insufficiently relevant passages |
| No legal citations | Return document names, articles and page numbers |
| Temporary Flask response | Connect the API to the complete RAG pipeline |
| Local configuration | Introduce secure environment-based configuration |
| In-memory embedding generation | Stream document processing in batches |
| No automated evaluation | Build a legal question-answer evaluation dataset |

---

## 🗺️ Roadmap

### Phase 1 — Core RAG Implementation

- [x] Collect Moroccan legal reference documents
- [x] Implement text preprocessing
- [x] Generate vector embeddings using spaCy
- [x] Implement Pinecone vector storage
- [x] Implement semantic similarity search
- [x] Implement batch vector insertion
- [x] Build context-aware prompt construction
- [x] Implement conversation history formatting
- [x] Create a Flask API endpoint
- [ ] Complete end-to-end API integration

### Phase 2 — Retrieval Improvements

- [ ] Implement automatic PDF extraction
- [ ] Add OCR support for scanned legal documents
- [ ] Introduce multilingual sentence embeddings
- [ ] Implement legal article-based chunking
- [ ] Store document metadata
- [ ] Add hybrid keyword and semantic search
- [ ] Implement document reranking
- [ ] Add source citations

### Phase 3 — Application Development

- [ ] Build a web-based chatbot interface
- [ ] Add Arabic language support
- [ ] Add Moroccan Darija support
- [ ] Implement persistent conversation history
- [ ] Add streaming AI responses
- [ ] Support document uploads
- [ ] Build an administrative dashboard

### Phase 4 — Production and Evaluation

- [ ] Containerize the application with Docker
- [ ] Implement authentication and rate limiting
- [ ] Add automated unit and integration tests
- [ ] Implement CI/CD pipelines
- [ ] Deploy the application to a cloud environment
- [ ] Monitor retrieval quality and response latency
- [ ] Evaluate factual accuracy with legal professionals

---

## 📈 Evaluation Strategy

Future versions of the system should be evaluated using a structured dataset of Moroccan legal questions and verified reference passages.

The following metrics are proposed for evaluating system quality.

| Metric | Purpose |
|---|---|
| Recall@K | Measures whether relevant passages are retrieved |
| Precision@K | Measures the relevance of retrieved passages |
| Mean Reciprocal Rank | Evaluates the ranking of relevant documents |
| Answer Faithfulness | Measures whether answers are supported by retrieved context |
| Answer Relevance | Evaluates alignment with the original question |
| Citation Accuracy | Verifies the correctness of referenced legal sources |
| Response Latency | Measures end-to-end processing time |

No benchmark results are currently reported.

---

## 🔒 Security and Privacy

Legal conversations may contain sensitive personal or professional information.

Before using this application with real users, the following measures should be implemented.

- Store API credentials securely.
- Exclude secrets from version control.
- Validate and sanitize incoming requests.
- Avoid logging sensitive conversation content.
- Implement authentication and authorization.
- Protect communication through HTTPS.
- Review external AI service data-processing policies.
- Implement appropriate data retention controls.
- Restrict access to private legal documents.

---

## ⚖️ Legal Disclaimer

This project is intended for educational and research purposes.

AI-generated responses may contain incomplete, inaccurate or outdated information. Retrieved documents may also represent earlier versions of Moroccan legislation.

The application does not provide professional legal advice.

Users should verify information using current official legal sources and consult a qualified legal professional before making legal decisions.

---

## 🤝 Contributing

Contributions are welcome, particularly in the following areas:

- Legal document preprocessing
- French and Arabic NLP
- Multilingual embeddings
- Retrieval optimization
- RAG evaluation
- API development
- User interface development
- Automated testing

To contribute:

1. Fork the repository.
2. Create a feature branch.
3. Implement your changes.
4. Add relevant tests and documentation.
5. Submit a pull request.

```bash
git checkout -b feature/improve-retrieval

git commit -m "Improve legal document retrieval"

git push origin feature/improve-retrieval
```

---

## 📄 License

The source code is distributed under the Apache License 2.0.

See the [LICENSE](LICENSE) file for more information.

Third-party legal documents and external services remain subject to their respective terms and applicable rights.

---

## 👨‍💻 Author

**Mounir Ait Hammadi**

Software Engineering | Data Engineering | Artificial Intelligence

📍 Agadir, Morocco

[![GitHub](https://img.shields.io/badge/GitHub-Mouniraithammadi-181717?style=for-the-badge&logo=github)](https://github.com/Mouniraithammadi)

---

<div align="center">

**Exploring the intersection of Artificial Intelligence, Information Retrieval and Moroccan Law.**

⭐ If you find this project useful, consider giving it a star.

</div>

---

**Topics** · [python](https://github.com/topics/python) · [retrieval-augmented-generation](https://github.com/topics/retrieval-augmented-generation) · [pinecone](https://github.com/topics/pinecone) · [nlp](https://github.com/topics/nlp)
