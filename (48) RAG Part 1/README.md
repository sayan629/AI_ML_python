<div align="center">

<img src="https://capsule-render.vercel.app/api?type=venom&color=0:1a0b2e,50:4a1d6e,100:be185d&height=300&section=header&text=RAG%20Pipeline&fontSize=80&fontColor=ffffff&animation=twinkling&fontAlignY=38&desc=%F0%9F%93%9A%20Retrieval%20%C2%B7%20Augmentation%20%C2%B7%20Generation%20%F0%9F%9A%80&descSize=22&descAlignY=60&stroke=ec4899&strokeWidth=2" alt="RAG Banner" width="100%"/>

<a href="https://git.io/typing-svg">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=24&duration=3000&pause=900&color=EC4899&center=true&vCenter=true&width=780&height=50&lines=RAG+Part+1+%E2%80%A2+Retrieval+Augmented+Generation;RAG+is+like+an+Open+Book+Exam+%F0%9F%93%96;Ingestion+%E2%86%92+Embedding+%E2%86%92+Vector+DB+%F0%9F%97%84%EF%B8%8F;Query+%E2%86%92+Retrieval+%E2%86%92+Augmentation+%E2%86%92+Answer+%E2%9C%A8" alt="Typing SVG" />
</a>

<br/>

<img src="https://img.shields.io/badge/RAG-BE185D?style=for-the-badge&logo=openai&logoColor=white"/>
<img src="https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white"/>
<img src="https://img.shields.io/badge/ChromaDB-FF6F00?style=for-the-badge&logo=databricks&logoColor=white"/>
<img src="https://img.shields.io/badge/Sentence%20Transformers-8A2BE2?style=for-the-badge&logo=huggingface&logoColor=white"/>
<img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white"/>

<br/><br/>

<img src="https://img.shields.io/badge/Part-1-ec4899?style=flat-square"/>
<img src="https://img.shields.io/badge/Notes%20by-Sayan%20Pal-0A66C2?style=flat-square&logo=bookstack&logoColor=white"/>
<img src="https://img.shields.io/badge/Made%20with-Markdown-1f1f1f?style=flat-square&logo=markdown&logoColor=white"/>

<br/><br/>

<a href="https://docs.langchain.com/oss/python/deepagents/rag">
  <img src="https://img.shields.io/badge/📖%20Official%20RAG%20Documentation-LangChain-1C3C3C?style=for-the-badge" alt="RAG Documentation"/>
</a>

</div>

<br/>

> [!NOTE]
> **RAG (Retrieval-Augmented Generation)** lets an LLM **look up relevant information from external sources before answering**. These notes cover the idea, the architecture, both pipelines, and a working Python implementation with **LangChain, Sentence-Transformers and ChromaDB**.

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🧭 Roadmap

<div align="center">

| | | |
|:---:|:---:|:---:|
| **🤔 01**<br/>[Introduction to RAG](#-1-introduction-to-rag) | **📥 02**<br/>[Ingestion Pipeline](#-2-ingestion-pipeline) | **📤 03**<br/>[Retrieval & Generation](#-3-retrieval--generation-pipeline) |
| **🔎 04**<br/>[What Does RAG Retrieve?](#-4-what-does-rag-actually-retrieve) | **🧰 05**<br/>[RAG with LangChain](#-5-rag-with-langchain-implementation) | **🏭 06**<br/>[RAG in Production](#-6-where-rag-is-used-in-production) |
| **🚧 07**<br/>[Beyond Chunks](#-7-when-chunk-retrieval-stops-being-enough) | **📖 08**<br/>[Documentation](#-8-rag-documentation) | |

</div>

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🤔 1. Introduction to RAG

### 🧊 Traditional LLM

A traditional LLM answers **only from the data it was trained on**.

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#fce7f3','primaryBorderColor':'#be185d','lineColor':'#be185d','fontSize':'15px'}}}%%
flowchart LR
    U(["👤 User"]) -- Query --> L(("🧠 LLM<br/>trained on<br/>training data")) --> O(["📤 Output Generated"])
    style L fill:#ede9fe,stroke:#8b5cf6,stroke-width:2px
```

**⚠️ Disadvantages**

<div align="center">

| 🌀 Hallucination | 🕰️ Not up to date |
|:---:|:---:|
| The model **makes things up** | It only knows what it saw during training |

</div>

### 💡 Enter RAG

> **RAG allows the LLM to retrieve relevant information from external sources before generating an answer.**

> [!TIP]
> 📖 **RAG is like an open-book exam**: the model gets to look things up instead of answering from memory.
> 🔍 **Perplexity AI** uses a RAG-like approach.

### 🏗️ RAG Architecture

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#fce7f3','primaryBorderColor':'#be185d','lineColor':'#be185d','fontSize':'15px'}}}%%
flowchart LR
    subgraph ING ["📥 INGESTION  (one-time)"]
        direction LR
        D["Data Ingestion"] --> E["Embedding"] --> V[("🗄️ Vector DB")]
    end
    subgraph QRY ["📤 QUERY TIME"]
        direction LR
        U(["👤 Query"]) --> QP["Query Processing"]
    end
    QP --> V
    V -- Retrieval --> A["Augmentation"]
    A --> L(("🧠 LLM"))
    L --> G(["✅ Generation"])
    style ING fill:#dbeafe,stroke:#3b82f6
    style QRY fill:#fef3c7,stroke:#f59e0b
    style V fill:#ede9fe,stroke:#8b5cf6,stroke-width:2px
    style G fill:#bbf7d0,stroke:#22c55e
```

### 🗄️ Traditional DB vs Vector DB

<div align="center">

| | 🏛️ Traditional DB | 🧭 Vector DB |
|:---|:---|:---|
| **Stores** | **Structured data**, retrieved using conditions | **Numerical vectors (embeddings)** |
| **Searches for** | **Exact** word / sentence match | Information based on **semantic similarity** |
| **Example** | `SELECT * FROM students WHERE course = 'MCA';` | Finds content with **related meaning** |

</div>

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 📥 2. Ingestion Pipeline

> The **one-time preparation step**: turn your documents into a searchable **knowledge base**.

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#fce7f3','primaryBorderColor':'#be185d','lineColor':'#be185d','fontSize':'15px'}}}%%
flowchart LR
    A["📄 Data Ingestion<br/>(Documents)"] --> B["🧹 Process / Clean"] --> C["✂️ Chunks"] --> D["🔢 Embedding<br/>(text → numbers)"] --> E[("🗄️ Vector DB")] --> F(["📚 Knowledge Base"])
    style A fill:#fde68a,stroke:#f59e0b
    style E fill:#ede9fe,stroke:#8b5cf6,stroke-width:2px
    style F fill:#bbf7d0,stroke:#22c55e
```

<div align="center">

| Step | What happens | Tools from the notes |
|:---:|:---|:---|
| 📄 **Data Ingestion** | Load raw documents (PDF, text, ...) | Document loaders |
| 🧹 **Process / Clean** | Remove noise, prepare the text | n/a |
| ✂️ **Chunks** | Split large documents into small pieces | Text splitters |
| 🔢 **Embedding** | Convert text into **vector embeddings** | OpenAI Embedding model, Sentence Transformer |
| 🗄️ **Vector DB** | Store the vectors, forming the **knowledge base** | Pinecone, FAISS (and ChromaDB in the code) |

</div>

### 🖼️ The full RAG pipeline

<div align="center">
  <img src="assets/rag-pipeline.png" alt="RAG Pipeline: ingestion and retrieval" width="100%"/>
  <br/>
  <sub><i>PDFs → extract → chunks → embeddings → semantic index (knowledge base) → query → top-K retrieval → LLM → answer</i></sub>
</div>

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 📤 3. Retrieval & Generation Pipeline

> The **query-time step**: find the most relevant chunks and let the LLM answer using them.

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#fce7f3','primaryBorderColor':'#be185d','lineColor':'#be185d','fontSize':'15px'}}}%%
flowchart LR
    Q(["👤 Query"]) --> QE["🔢 Query Embedding"]
    QE --> S[("🗄️ Vector DB<br/>Semantic / Similarity Search")]
    S --> K["🏆 Top-K Similar Results<br/>+ Prompt"]
    K --> L(("🧠 LLM"))
    L --> O(["✅ Output Generated"])
    style S fill:#ede9fe,stroke:#8b5cf6,stroke-width:2px
    style O fill:#bbf7d0,stroke:#22c55e
```

### 🧮 Cosine Similarity

Used to **measure how similar two vectors are** by calculating the **cosine of the angle between them**.

$$\cos\theta = \frac{A \cdot B}{\lVert A \rVert \, \lVert B \rVert}$$

<div align="center">

| 🗣️ NLP | 🔍 Semantic Search | 🗄️ Vector Databases | 📚 RAG |
|:---:|:---:|:---:|:---:|

</div>

### ✨ Augmentation: what the LLM actually sees

RAG **doesn't retrain** the model. It simply adds the retrieved context to the user's question, so the LLM has relevant information to work with.

<div align="center">
  <img src="assets/what-the-llm-sees-with-rag.png" alt="What the LLM sees with RAG" width="85%"/>
  <br/>
  <sub><i>Without RAG the model guesses; with RAG it answers from retrieved sources · Image: cognee</i></sub>
</div>

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🔎 4. What Does RAG Actually Retrieve?

> RAG doesn't pull a finished answer out of the knowledge base. It retrieves the **most relevant passages (chunks)** and **passes them to the model as context**.

<div align="center">
  <img src="assets/what-does-rag-retrieve.png" alt="What does RAG actually retrieve" width="100%"/>
  <br/>
  <sub><i>The question is matched against stored chunks; only the best ones go to the next step · Image: cognee</i></sub>
</div>

<br/>

<div align="center">

| ✅ Retrieval does | ❌ Retrieval does **not** |
|:---|:---|
| Select relevant information from the knowledge source | Send the entire database |
| Pass the best chunks on to augmentation | Generate the answer itself |

</div>

### 🎯 Retrieval quality decides answer quality

<div align="center">
  <img src="assets/good-vs-poor-retrieval.png" alt="Poor retrieval vs good retrieval" width="85%"/>
  <br/>
  <sub><i>Better retrieval gives the model better context, which gives better answers · Image: cognee</i></sub>
</div>

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🧰 5. RAG with LangChain (Implementation)

> Built step by step in a Jupyter notebook (`RAG_pipeline.ipynb`).

### 📦 Install

```bash
pip install langchain langchain-core langchain-community pypdf pymupdf sentence-transformers chromadb
pip install -U langchain-text-splitters
```

### 🧱 The building blocks

<div align="center">

| # | Component | Purpose | Tool used |
|:---:|:---|:---|:---|
| 1 | **Document loading** | Turn files into LangChain `Document` objects (`page_content` + `metadata`) | `TextLoader`, `PyPDFLoader` |
| 2 | **Chunking** | Split into pieces (`chunk_size=500`, `chunk_overlap=50`) | `RecursiveCharacterTextSplitter` |
| 3 | **Embedding** | Convert chunks into vectors | `SentenceTransformer("all-MiniLM-L6-v2")` |
| 4 | **Vector store** | Persist embeddings, text and metadata | `chromadb.PersistentClient` |
| 5 | **Retriever** | Embed the query and fetch top-K similar chunks | `RAGRetrivel` class |

</div>

<details>
<summary><b>📄 1. Load PDFs → Documents</b></summary>

```python
import os
from langchain_community.document_loaders.pdf import PyPDFLoader

def load_all_pdfs():
    folder_path = "data/pdfs"
    all_docs = []
    for filename in os.listdir(folder_path):
        if filename.lower().endswith(".pdf"):
            loader = PyPDFLoader(os.path.join(folder_path, filename))
            all_docs.extend(loader.load())
    return all_docs

all_pdf_documents = load_all_pdfs()
```

</details>

<details>
<summary><b>✂️ 2. Split into chunks</b></summary>

```python
from langchain_text_splitters import RecursiveCharacterTextSplitter

def split_doc(documents, chunk_size=500, chunk_overlap=50):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
    )
    return splitter.split_documents(documents)

chunks = split_doc(all_pdf_documents)
```

> 💡 The **overlap** keeps context from being cut off between neighbouring chunks.

</details>

<details>
<summary><b>🔢 3. Create embeddings</b></summary>

```python
from sentence_transformers import SentenceTransformer

class EmbeddingManager:
    def __init__(self, model_name="all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)

    def generate_embeddings(self, text):
        return self.model.encode(text, show_progress_bar=True)

embedding_manager = EmbeddingManager()
```

</details>

<details>
<summary><b>🗄️ 4. Vector store with ChromaDB</b></summary>

```python
import chromadb

class VectorStoreManager:
    def __init__(self, persist_directory="data/vector_store",
                 collection_name="pdf_documents"):
        self.client = chromadb.PersistentClient(path=persist_directory)
        self.collection = self.client.get_or_create_collection(
            name=collection_name,
            metadata={"description": "vector store collection for pdf embeddings in RAG"},
        )

    # add_documents(documents, embeddings) stores, for every chunk:
    #   id  ·  embedding  ·  text (document)  ·  metadata

vector_store = VectorStoreManager()

# chunks → embeddings → vector store
texts = [doc.page_content for doc in chunks]
embeddings = embedding_manager.generate_embeddings(texts)
vector_store.add_documents(chunks, embeddings)
```

</details>

<details>
<summary><b>🔎 5. Retriever (semantic search)</b></summary>

```python
class RAGRetrivel:
    def __init__(self, embedding_manager, vector_store):
        self.embedding_manager = embedding_manager
        self.vector_store = vector_store

    def retrive(self, query, top_k=5, score_threshold=0):
        # query → embedding
        query_embedding = self.embedding_manager.generate_embeddings([query])[0]

        # semantic search in the vector store
        results = self.vector_store.collection.query(
            query_embeddings=[query_embedding.tolist()],
            n_results=top_k,
        )
        # similarity_score = 1 - distance  → keep scores >= score_threshold
        ...

rag_retriever = RAGRetrivel(embedding_manager, vector_store)
rag_retriever.retrive("what is RAG ?")
```

</details>

> [!IMPORTANT]
> Each retrieved result carries its **text, metadata, distance, similarity score and rank**, so you can inspect exactly what will be sent to the LLM.

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🏭 6. Where RAG Is Used in Production

> RAG shines when the knowledge base is **too large, too private, or too fast-changing** to live in the model's weights.

<div align="center">
  <img src="assets/rag-in-production.png" alt="Where RAG is used in production" width="100%"/>
  <br/>
  <sub><i>Real-world use cases where retrieval-augmented generation delivers value · Image: cognee</i></sub>
</div>

<br/>

<div align="center">

| Use case | What RAG does |
|:---|:---|
| 🎧 **Customer Support Assistants** | Answer questions using product docs, policies, past tickets and internal guides |
| 🔍 **Internal Knowledge Search** | Find information across wikis, docs, presentations and knowledge bases |
| 📖 **Documentation Q&A** | Ask questions about complex docs, APIs or technical manuals |
| 🔬 **Research Assistants** | Synthesize findings from papers, reports, datasets and domain literature |
| 🤖 **AI Agents & Copilots** | Give agents context and memory so they decide and act better |

</div>

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🚧 7. When Chunk Retrieval Stops Being Enough

> **Chunks contain facts. Relationships connect them.** Standard RAG retrieves isolated passages, so the model has to piece the answer together by itself.

<div align="center">
  <img src="assets/chunks-vs-connected-knowledge.png" alt="Chunk retrieval vs connected knowledge" width="85%"/>
  <br/>
  <sub><i>Standard RAG returns passages; some questions need connected, multi-hop knowledge · Image: cognee</i></sub>
</div>

<br/>

<div align="center">

| 🧩 Standard RAG (chunks) | 🕸️ Connected knowledge |
|:---|:---|
| Retrieves relevant **passages** | Captures **relationships between entities** |
| Each chunk is isolated | Adds **version awareness**, **provenance** and **multi-hop reasoning** |

</div>

> [!TIP]
> The limit is structural: **chunks retrieve passages, not relationships.**

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 📖 8. RAG Documentation

<div align="center">

<a href="https://docs.langchain.com/oss/python/deepagents/rag">
  <img src="https://img.shields.io/badge/Open-RAG%20Documentation-be185d?style=for-the-badge&logo=readthedocs&logoColor=white" alt="RAG Documentation"/>
</a>

<br/>

🔗 **https://docs.langchain.com/oss/python/deepagents/rag**

</div>

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🗺️ Quick Summary

```mermaid
mindmap
  root((RAG))
    Why
      Hallucination
      Outdated knowledge
    Ingestion
      Load documents
      Chunks
      Embeddings
      Vector DB
    Retrieval
      Query embedding
      Semantic search
      Top-K results
      Cosine similarity
    Generation
      Augmented prompt
      LLM answer
    Stack
      LangChain
      Sentence Transformers
      ChromaDB
```

<br/>

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:1a0b2e,50:4a1d6e,100:be185d&height=140&section=footer" width="100%"/>

### ✍️ Made with ❤️ by **Sayan Pal**

<a href="https://www.linkedin.com/in/sayanpal04/">
  <img src="https://img.shields.io/badge/Connect%20on%20LinkedIn-Sayan%20Pal-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/>
</a>

<br/><br/>

<sub>⭐ If these notes helped you, drop a star on the repo and share it with a friend!</sub>

</div>
