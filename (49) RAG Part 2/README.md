<div align="center">

<img src="https://capsule-render.vercel.app/api?type=venom&color=0:0f172a,50:134e4a,100:f55036&height=300&section=header&text=RAG%20%C3%97%20LLMs&fontSize=80&fontColor=ffffff&animation=twinkling&fontAlignY=38&desc=%F0%9F%94%91%20API%20Keys%20%C2%B7%20GPT%20%C2%B7%20Groq%20%C2%B7%20Grounded%20Answers%20%E2%9A%A1&descSize=22&descAlignY=60&stroke=f55036&strokeWidth=2" alt="RAG Part 2 Banner" width="100%"/>

<a href="https://git.io/typing-svg">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=24&duration=3000&pause=900&color=F55036&center=true&vCenter=true&width=780&height=50&lines=RAG+Part+2+%E2%80%A2+Integration+with+LLMs;Creating+API+Keys+%F0%9F%94%91;RAG+with+GPT+%F0%9F%9F%A2;RAG+with+Groq+%E2%9A%A1" alt="Typing SVG" />
</a>

<br/>

<img src="https://img.shields.io/badge/RAG-BE185D?style=for-the-badge&logo=openai&logoColor=white"/>
<img src="https://img.shields.io/badge/OpenAI%20GPT-412991?style=for-the-badge&logo=openai&logoColor=white"/>
<img src="https://img.shields.io/badge/Groq-F55036?style=for-the-badge"/>
<img src="https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white"/>
<img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white"/>

<br/><br/>

<img src="https://img.shields.io/badge/Part-2-f55036?style=flat-square"/>
<img src="https://img.shields.io/badge/Notes%20by-Sayan%20Pal-0A66C2?style=flat-square&logo=bookstack&logoColor=white"/>
<img src="https://img.shields.io/badge/Made%20with-Markdown-1f1f1f?style=flat-square&logo=markdown&logoColor=white"/>

<br/><br/>

<a href="https://docs.langchain.com/oss/python/deepagents/rag">
  <img src="https://img.shields.io/badge/📖%20Official%20RAG%20Documentation-LangChain-1C3C3C?style=for-the-badge" alt="RAG Documentation"/>
</a>

</div>

<br/>

> [!NOTE]
> In **Part 1** we built the retrieval side of RAG. In **Part 2** we plug in the **brain**: an **LLM** that reads the retrieved chunks and writes a grounded answer, first with **OpenAI GPT**, then with **Groq**.

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🧭 Roadmap

<div align="center">

| | | | |
|:---:|:---:|:---:|:---:|
| **🔗 01**<br/>[RAG + LLM Integration](#-1-rag-integration-with-llms) | **🔑 02**<br/>[Creating API Keys](#-2-creating-api-keys) | **🟢 03**<br/>[RAG with GPT](#-3-rag-with-gpt) | **⚡ 04**<br/>[RAG with Groq](#-4-rag-with-groq) |

</div>

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🔗 1. RAG (Integration with LLMs)

### 💡 What does "integration" mean?

In Part 1 the **retriever** could already find the most relevant chunks. Integration means **handing those chunks to an LLM**, so the LLM answers **from your data** instead of from memory alone.

<div align="center">

| 🔎 Retriever (Part 1) | 🧠 LLM (Part 2) |
|:---:|:---:|
| **Finds** the right chunks | **Reads** them and **writes** the answer |

</div>

### 🧭 Methodology: step by step

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#ccfbf1','primaryBorderColor':'#0f766e','lineColor':'#0f766e','fontSize':'15px'}}}%%
flowchart LR
    Q(["👤 1. User Query"]) --> R["🔎 2. Retrieve<br/>top-K chunks"]
    R --> C["📄 3. Build Context<br/>join chunk texts"]
    C --> P["📝 4. Augmented Prompt<br/>context + question"]
    P --> L(("🧠 5. LLM<br/>GPT / Groq"))
    L --> A(["✅ 6. Grounded Answer"])
    style Q fill:#fde68a,stroke:#f59e0b
    style L fill:#ede9fe,stroke:#8b5cf6,stroke-width:2px
    style A fill:#bbf7d0,stroke:#22c55e
```

<div align="center">

| Step | Action | Why it matters |
|:---:|:---|:---|
| **1** | Receive the **user query** | The question to answer |
| **2** | **Retrieve** top-K similar chunks from the vector store | Finds only the relevant knowledge |
| **3** | **Join** chunk texts into one **context** string | Gives the LLM something readable |
| **4** | Build an **augmented prompt**: instructions + context + question | Tells the LLM to answer *using the context* |
| **5** | Send the prompt to the **LLM** (GPT or Groq) | Generates the answer |
| **6** | Return the **grounded answer** | Fewer hallucinations, up-to-date facts |

</div>

### 🖼️ Where the LLM fits in the pipeline

<div align="center">
  <img src="assets/rag-pipeline.png" alt="RAG pipeline: retrieved chunks become the LLM's context" width="100%"/>
  <br/>
  <sub><i>Retrieved results become the context handed to the Large Language Model</i></sub>
</div>

### ✨ What the LLM actually sees

<div align="center">
  <img src="assets/what-the-llm-sees-with-rag.png" alt="What the LLM sees with RAG" width="85%"/>
  <br/>
  <sub><i>RAG doesn't retrain the model; it just adds retrieved context to the question · Image: cognee</i></sub>
</div>

### 📝 The augmented prompt (template)

```python
prompt = f"""Answer the question using ONLY the context below.
If the answer is not in the context, say "I don't know".

Context:
{context}

Question: {query}

Answer:"""
```

> [!TIP]
> The line *"use only the context"* is what keeps the model **grounded** and reduces **hallucination**.

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🔑 2. Creating API Keys

> An **API key** is a secret password that lets your code call a hosted LLM. You need one for each provider.

### 🟢 OpenAI (for GPT)

1. Go to **[platform.openai.com](https://platform.openai.com)** and **sign in / sign up**.
2. Open the **API keys** page from the dashboard.
3. Click **Create new secret key**, give it a name, and **copy it immediately**. It is shown only once.
4. Make sure your account has **billing / credits** set up, since the OpenAI API is a paid service.

### ⚡ Groq

1. Go to **[console.groq.com](https://console.groq.com)** and **sign in / sign up**.
2. Open the **API Keys** tab.
3. Click **Create API Key**, name it, and **copy it**.
4. Groq offers a free tier to get started (limits may change, so check their docs).

### 📦 Install the packages

```bash
pip install python-dotenv langchain-openai langchain-groq
```

### 🔐 Store keys safely with a `.env` file

Create a file named exactly **`.env`** in your project folder:

```env
OPENAI_API_KEY=your_openai_key_here
GROQ_API_KEY=your_groq_key_here
```

Load it in Python:

```python
from dotenv import load_dotenv
load_dotenv()   # reads the keys so LangChain can find them automatically
```

> [!IMPORTANT]
> 🚨 **Never hard-code or upload your keys.** Add `.env` to your `.gitignore` before your first commit. If a key ever leaks, **delete it and create a new one**.

<div align="center">

| ✅ Do | ❌ Don't |
|:---|:---|
| Keep keys in `.env` | Paste keys directly in code |
| Add `.env` to `.gitignore` | Push keys to GitHub |
| Revoke leaked keys right away | Share keys in screenshots or chats |

</div>

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🟢 3. RAG with GPT

> Use **OpenAI's GPT** model as the generator through LangChain's `ChatOpenAI`.

### 🧩 Setup

```python
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

llm_gpt = ChatOpenAI(
    model="gpt-4o-mini",   # check OpenAI's docs for the latest model names
    temperature=0,         # 0 = focused, less random answers
)
```

### 🔁 The RAG function (reusable for any LLM)

```python
def rag_answer(query, retriever, llm, top_k=5):
    # 1) Retrieve the most similar chunks (from Part 1)
    results = retriever.retrive(query, top_k=top_k)

    if not results:
        return "No relevant context found."

    # 2) Build the context
    context = "\n\n".join(r["document"] for r in results)

    # 3) Augment the prompt
    prompt = f"""Answer the question using ONLY the context below.
If the answer is not in the context, say "I don't know".

Context:
{context}

Question: {query}

Answer:"""

    # 4) Generate
    return llm.invoke(prompt).content
```

### ▶️ Run it

```python
answer = rag_answer("what is RAG ?", rag_retriever, llm_gpt)
print(answer)
```

<div align="center">

| 🟢 GPT highlights |
|:---|
| Strong general reasoning and writing |
| Hosted by OpenAI, **paid** per usage |
| Easy to use through `langchain-openai` |

</div>

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## ⚡ 4. RAG with Groq

> **Groq** serves open models (such as Llama) with very **fast inference**. Because LangChain gives every LLM the same interface, **only the LLM object changes**. The RAG function stays the same.

### 🧩 Setup

```python
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm_groq = ChatGroq(
    model="llama-3.3-70b-versatile",   # see console.groq.com/docs/models for current models
    temperature=0,
)
```

### ▶️ Run it (same function, new LLM)

```python
answer = rag_answer("what is RAG ?", rag_retriever, llm_groq)
print(answer)
```

> [!TIP]
> Because `rag_answer(query, retriever, llm)` takes the LLM as a parameter, you can **swap GPT ↔ Groq** with a single argument and compare the answers.

### 🆚 GPT vs Groq at a glance

<div align="center">

| | 🟢 OpenAI GPT | ⚡ Groq |
|:---|:---|:---|
| **LangChain class** | `ChatOpenAI` | `ChatGroq` |
| **Package** | `langchain-openai` | `langchain-groq` |
| **Env variable** | `OPENAI_API_KEY` | `GROQ_API_KEY` |
| **Models** | OpenAI GPT models | Open models (e.g. Llama) |
| **Known for** | Quality and ecosystem | Fast inference |
| **Key page** | platform.openai.com | console.groq.com |

</div>

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🔗 Useful Links

<div align="center">

| 📖 Resource | Link |
|:---|:---|
| **RAG Documentation** | [docs.langchain.com/oss/python/deepagents/rag](https://docs.langchain.com/oss/python/deepagents/rag) |
| **ChatGroq (LangChain)** | [docs.langchain.com/oss/python/integrations/chat/groq](https://docs.langchain.com/oss/python/integrations/chat/groq) |
| **OpenAI Platform** | [platform.openai.com](https://platform.openai.com) |
| **Groq Console** | [console.groq.com](https://console.groq.com) |

</div>

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🗺️ Quick Summary

```mermaid
mindmap
  root((RAG + LLM))
    Integration
      Retrieve top-K
      Build context
      Augmented prompt
      LLM answers
    API Keys
      OpenAI
      Groq
      .env file
      Never share keys
    RAG with GPT
      langchain-openai
      ChatOpenAI
    RAG with Groq
      langchain-groq
      ChatGroq
      Fast inference
```

<br/>

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f172a,50:134e4a,100:f55036&height=140&section=footer" width="100%"/>

### ✍️ Made with ❤️ by **Sayan Pal**

<a href="https://www.linkedin.com/in/sayanpal04/">
  <img src="https://img.shields.io/badge/Connect%20on%20LinkedIn-Sayan%20Pal-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/>
</a>

<br/><br/>

<sub>⭐ If these notes helped you, drop a star on the repo and share it with a friend!</sub>

</div>
