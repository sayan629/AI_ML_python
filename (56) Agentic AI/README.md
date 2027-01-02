<div align="center">

<img src="https://capsule-render.vercel.app/api?type=venom&color=0:0d9488,50:7c3aed,100:f97316&height=300&section=header&text=Agentic%20AI&fontSize=88&fontColor=ffffff&animation=twinkling&fontAlignY=38&desc=Agents%20Tools%20Memory%20Teams&descSize=28&descAlignY=62&stroke=ffffff&strokeWidth=1" alt="Agentic AI banner" width="100%"/>

<a href="https://git.io/typing-svg">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=24&duration=3000&pause=900&color=7C3AED&center=true&vCenter=true&width=780&height=50&lines=AI+that+works+on+its+own+%F0%9F%A4%96;Brain+%E2%80%A2+Tools+%E2%80%A2+Memory;Build+Agents+with+Agno+and+Groq;From+a+First+Agent+to+a+Streamlit+App" alt="Typing SVG" />
</a>

<br/>

<img src="https://img.shields.io/badge/Agentic-AI-7c3aed?style=for-the-badge&logo=openai&logoColor=white"/>
<img src="https://img.shields.io/badge/Framework-Agno-0d9488?style=for-the-badge"/>
<img src="https://img.shields.io/badge/LLM-Groq-f97316?style=for-the-badge"/>
<img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
<img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white"/>

<br/><br/>

[Intro](#-1-introduction-to-agentic-ai) • [Agentic AI vs Agents](#-2-agentic-ai-vs-ai-agents) • [Frameworks](#-3-frameworks-and-platforms) • [Core Concepts](#-4-core-concepts-of-agentic-ai) • [First Agent](#-5-our-first-agent-with-agno) • [Finance](#-6-build-a-finance-agent) • [Teams](#-7-teams-in-agno) • [Memory](#-8-agents-with-memory) • [Author](#-author)

</div>

<br/>

> [!NOTE]
> **Agentic AI** is a type of AI that can **work on its own instead of waiting for step-by-step instructions.** These notes cover the concepts, the main workflow patterns, and hands-on agents built with **Agno** and **Groq**: a travel agent, a finance agent, a multi-agent team, and an agent with memory.

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🧭 Roadmap

<div align="center">

| | | |
|:---:|:---:|:---:|
| **🤖 01**<br/>[Introduction](#-1-introduction-to-agentic-ai) | **🆚 02**<br/>[Agentic AI vs AI Agents](#-2-agentic-ai-vs-ai-agents) | **🧰 03**<br/>[Frameworks and Platforms](#-3-frameworks-and-platforms) |
| **🧠 04**<br/>[Core Concepts](#-4-core-concepts-of-agentic-ai) | **🚀 05**<br/>[Our First Agent](#-5-our-first-agent-with-agno) | **📈 06**<br/>[Finance Agent](#-6-build-a-finance-agent) |
| **👥 07**<br/>[Teams in Agno](#-7-teams-in-agno) | **💾 08**<br/>[Agents with Memory](#-8-agents-with-memory) | **🎬 09**<br/>[YouTube Video Analyzer](#-9-youtube-video-analyzer) |
| **🌐 10**<br/>[Deploy with Streamlit](#-10-deploy-an-agent-with-streamlit) | **📌 +**<br/>[Quick Summary](#-quick-summary) | **🔗 +**<br/>[Further Reading](#-further-reading) |

</div>

### 🧭 Methodology: how an agent gets built

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#ede9fe','primaryBorderColor':'#7c3aed','lineColor':'#0d9488','fontSize':'15px'}}}%%
flowchart LR
    A["🎯 1. Define the<br/>goal"] --> B["🧰 2. Pick a<br/>framework"]
    B --> C["🧠 3. Choose the<br/>model (brain)"]
    C --> D["🔧 4. Add tools"]
    D --> E["📝 5. Write<br/>instructions"]
    E --> F["💾 6. Add memory<br/>or a team"]
    F --> G["🧪 7. Test and<br/>debug"]
    G --> H(["🌐 8. Deploy<br/>with Streamlit"])
    style A fill:#fde68a,stroke:#f59e0b
    style H fill:#bbf7d0,stroke:#22c55e
```

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🤖 1. Introduction to Agentic AI

<div align="center">

| 🤖 Agentic AI | 🧩 AI Agents |
|:---|:---|
| A type of AI that can **work on its own** instead of waiting for step-by-step instructions | **Programs or systems** that follow **predefined instructions** to complete a **specific task** |

</div>

### 🧱 What is inside an agent?

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#ede9fe','primaryBorderColor':'#7c3aed','lineColor':'#0d9488','fontSize':'15px'}}}%%
flowchart TD
    subgraph AG ["🤖 AGENT  (some level of autonomy)"]
        direction LR
        B["🧠 Brain<br/>LLM"]
        T["🔧 Tools"]
        M["💾 Memory"]
    end
    U(["👤 User goal"]) --> AG --> R(["✅ Result"])
    style AG fill:#f5f3ff,stroke:#7c3aed
    style B fill:#dbeafe,stroke:#3b82f6
    style T fill:#fef3c7,stroke:#f59e0b
    style M fill:#dcfce7,stroke:#22c55e
```

<div align="center">

| Part | Role |
|:---:|:---|
| 🧠 **Brain (LLM)** | Understands the goal and decides what to do |
| 🔧 **Tools** | Let the agent act in the real world |
| 💾 **Memory** | Remembers the conversation and the user |

</div>

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🆚 2. Agentic AI vs AI Agents

<div align="center">

| # | 🧩 AI Agents | 🤖 Agentic AI |
|:---:|:---|:---|
| **1** | Perform **predefined tasks** based on given instructions | Work towards **self-defined or high-level goals** with minimal human input |
| **2** | **Low to moderate** autonomy: needs a prompt to act | **High** autonomy: acts without direct prompts |
| **3** | **Task-focused** | **Goal-driven** |
| **4** | **Limited** learning capabilities | **Strong** learning capabilities |
| **Examples** | Chatbot, RPA bot | AutoGPT, AI research agent |

</div>

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🧰 3. Frameworks and Platforms

### 💻 Popular code frameworks

<div align="center">

| 🕸️ LangGraph | 🤝 AutoGen | 🦙 LlamaIndex | 🚣 CrewAI | 🧪 **Agno** |
|:---:|:---:|:---:|:---:|:---:|
| | | | | *used in these notes* |

</div>

### 🧩 No-code / low-code tools

<div align="center">

| 🔗 n8n | 🌊 LangFlow | 🛠️ AutoGen Studio |
|:---:|:---:|:---:|

</div>

### 🛒 Example: a complete sales workflow in n8n

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#ede9fe','primaryBorderColor':'#7c3aed','lineColor':'#0d9488','fontSize':'15px'}}}%%
flowchart LR
    A["⭐ Get review"] --> B["📊 Apply K-Means<br/>algorithm"]
    B --> C["🗂️ Clusters<br/>to list"]
    C --> D["🤖 Customer insight<br/>agents"]
    M(["🧠 Model: ChatGPT"]) -.-> D
    D --> E(["📄 Insights to<br/>Google Sheet"])
    style D fill:#ede9fe,stroke:#7c3aed,stroke-width:2px
    style E fill:#bbf7d0,stroke:#22c55e
```

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🧠 4. Core Concepts of Agentic AI

<div align="center">

| Concept | Meaning |
|:---|:---|
| 🧠 **Model** | The **brain** (GPT, Gemini, ...) |
| 🔧 **Tools** | Provide **real-world capabilities** (web search, APIs, ...) |
| 💾 **Memory** | A database with three kinds: **short-term** (current conversation), **long-term** (user preferences) and **vector** (RAG) |
| 🔁 **Workflow** | A **structured sequence of steps** where AI models and tools work together to complete a task |

</div>

### 🔁 Workflow patterns

The five patterns below are the building blocks of most agent systems. They are also described in Anthropic's article [Building effective agents](https://www.anthropic.com/research/building-effective-agents).

#### 1️⃣ Prompt chaining

Each LLM call feeds the next. A **gate** checks the output; if the check fails, the workflow **exits**.

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#ede9fe','primaryBorderColor':'#7c3aed','lineColor':'#0d9488','fontSize':'15px'}}}%%
flowchart LR
    I(["📥 Input"]) --> L1["LLM call 1"] -- "output 1" --> G{"🚦 Gate"}
    G -- "Pass" --> L2["LLM call 2"] -- "output 2" --> L3["LLM call 3"] --> O(["✅ Out"])
    G -- "Fail" --> X(["⛔ Exit"])
    style G fill:#fde68a,stroke:#f59e0b
    style X fill:#fecaca,stroke:#ef4444
    style O fill:#bbf7d0,stroke:#22c55e
```

#### 2️⃣ Parallelization

Several LLM calls run **at the same time**; an **aggregator** combines the results.

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#ede9fe','primaryBorderColor':'#7c3aed','lineColor':'#0d9488','fontSize':'15px'}}}%%
flowchart LR
    I(["📥 Input"]) --> A["LLM call 1"] --> AG["🧮 Aggregator"]
    I --> B["LLM call 2"] --> AG
    I --> C["LLM call 3"] --> AG
    AG --> O(["✅ Output"])
    style AG fill:#fde68a,stroke:#f59e0b
    style O fill:#bbf7d0,stroke:#22c55e
```

#### 3️⃣ Routing

An LLM **router** picks which LLM call should handle the input.

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#ede9fe','primaryBorderColor':'#7c3aed','lineColor':'#0d9488','fontSize':'15px'}}}%%
flowchart LR
    I(["📥 Input"]) --> R{"🧭 LLM call router"}
    R -.-> A["LLM call 1"] --> O(["✅ Output"])
    R -.-> B["LLM call 2"] --> O
    R -.-> C["LLM call 3"] --> O
    style R fill:#fde68a,stroke:#f59e0b
    style O fill:#bbf7d0,stroke:#22c55e
```

#### 4️⃣ Orchestrator workflow

An **orchestrator** splits the job into sub-tasks, and a **synthesizer** merges the answers.

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#ede9fe','primaryBorderColor':'#7c3aed','lineColor':'#0d9488','fontSize':'15px'}}}%%
flowchart LR
    I(["📥 Input"]) --> OR["🎛️ Orchestrator"]
    OR -.-> A["LLM call 1"] -.-> S["🧵 Synthesizer"]
    OR -.-> B["LLM call 2"] -.-> S
    OR -.-> C["LLM call 3"] -.-> S
    S --> O(["✅ Output"])
    style OR fill:#fde68a,stroke:#f59e0b
    style S fill:#fde68a,stroke:#f59e0b
    style O fill:#bbf7d0,stroke:#22c55e
```

#### 5️⃣ Evaluator-optimizer

A **generator** makes a solution and an **evaluator** judges it. If it is **rejected**, it goes back with **feedback**; if **accepted**, it becomes the output.

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#ede9fe','primaryBorderColor':'#7c3aed','lineColor':'#0d9488','fontSize':'15px'}}}%%
flowchart LR
    I(["📥 Input"]) --> G["✍️ LLM call<br/>Generator"]
    G -- "solution" --> E{"🔎 LLM call<br/>Evaluator"}
    E -- "Accepted" --> O(["✅ Output"])
    E -- "Rejected + feedback" --> G
    style E fill:#fde68a,stroke:#f59e0b
    style O fill:#bbf7d0,stroke:#22c55e
```

<div align="center">

| Pattern | Use it when |
|:---|:---|
| **Prompt chaining** | A task splits into fixed steps, with checks between them |
| **Parallelization** | Independent parts can run together |
| **Routing** | Different inputs need different specialists |
| **Orchestrator** | The sub-tasks are not known in advance |
| **Evaluator-optimizer** | Quality improves with review and feedback |

</div>

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🛠️ Setup for the hands-on agents

> [!NOTE]
> The code in sections 5 to 8 comes from the notes and the GitHub repository [AI_ML_python](https://github.com/sayan629/AI_ML_python) (folder `(56) Agentic AI`).

**1. Install the packages**

```bash
pip install -U agno groq python-dotenv yfinance duckduckgo-search rich
```

> If an import error names a missing package (for example a database or search helper), install it. Required packages can change between Agno versions, so check the [Agno docs](https://docs.agno.com).

**2. Create a `.env` file** with your Groq key (get one at [console.groq.com](https://console.groq.com)):

```env
GROQ_API_KEY=your_groq_api_key_here
```

> [!WARNING]
> Never commit `.env`. Add it to `.gitignore`.

**3. Run a script**

```bash
python finance.py
```

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🚀 5. Our First Agent with Agno

**Agno** is a **framework for building AI agents.** This first example is a **Travel Agent** built with Agno and Groq.

```python
from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.duckduckgo import DuckDuckGoTools
from dotenv import load_dotenv

load_dotenv()

def build_agent():
    return Agent(
        model=Groq(id="openai/gpt-oss-20b"),        # the brain
        tools=[DuckDuckGoTools()],                   # web search
        markdown=True,
        instructions="You are a helpful and Expert Travel Agent",
        add_datetime_to_context=True,
    )

# Initialize the agent
groq_agent = build_agent()

groq_agent.print_response("Is it safe to travel to Palestine?")
```

### 📖 What each part does

<div align="center">

| Piece | Explanation |
|:---|:---|
| `Agent(...)` | The agent that ties model, tools and instructions together |
| `model=Groq(id=...)` | The **LLM** (brain) served by Groq |
| `tools=[DuckDuckGoTools()]` | **DuckDuckGo** is the search engine used to **retrieve online information** |
| `markdown=True` | AI responses are **readable and structured** |
| `instructions=...` | Tells the agent **who it is** and how to behave |
| `add_datetime_to_context=True` | Gives the agent **date and time awareness** |
| `print_response(...)` | Sends a question and prints the answer |

</div>

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 📈 6. Build a Finance Agent

The **AI Investment Analyst** combines two tools: **`YFinanceTools()`** retrieves **financial and stock market data**, and **`DuckDuckGoTools()`** searches the web.

```python
from agno.agent import Agent
from agno.models.groq import Groq
from dotenv import load_dotenv
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.yfinance import YFinanceTools

load_dotenv()

def build_agent():
    return Agent(
        model=Groq(id="openai/gpt-oss-20b"),
        tools=[YFinanceTools(), DuckDuckGoTools()],
        markdown=True,
        add_datetime_to_context=True,
        description="You are an investment analyst that researches stock prices, analyst recommendations, and stock fundamentals.",
        instructions=["Use given tools whenever possible. Format your response using markdown and use tables to display data where possible."],
        debug_mode=True,
    )

agent = build_agent()

agent.print_response("Share the MSFT stock price and analyst recommendations")
```

<div align="center">

| New piece | Explanation |
|:---|:---|
| `YFinanceTools()` | **Retrieves financial and stock market data** |
| `description=...` | Defines the agent's **role** (an investment analyst) |
| `instructions=[...]` | **Use the tools whenever possible** and **show data in markdown tables** |
| `debug_mode=True` | **Displays debugging information** during execution |

</div>

> [!WARNING]
> Agent output is **information, not financial advice.** Always verify figures before acting on them.

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 👥 7. Teams in Agno

A **Team** coordinates several agents. Here, a **team leader** sends the same question to three language specialists and returns **all** of their answers.

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#ede9fe','primaryBorderColor':'#7c3aed','lineColor':'#0d9488','fontSize':'15px'}}}%%
flowchart LR
    Q(["❓ What is the Capital of India?"]) --> TL["👑 Team leader<br/>Answer and Translation Team"]
    TL --> E["🇬🇧 English Agent"]
    TL --> C["🇨🇳 Chinese Agent"]
    TL --> H["🇮🇳 Hindi Agent"]
    E --> R(["✅ All responses"])
    C --> R
    H --> R
    style TL fill:#fde68a,stroke:#f59e0b
    style R fill:#bbf7d0,stroke:#22c55e
```

```python
from agno.agent import Agent
from agno.models.groq import Groq
from agno.team import Team
from dotenv import load_dotenv

load_dotenv()

model = Groq(id="openai/gpt-oss-20b")

eng_agent   = Agent(name="English Agent", model=model, role="You answer questions in English")
chi_agent   = Agent(name="Chinese Agent", model=model, role="You answer questions in Chinese")
hindi_agent = Agent(name="Hindi Agent",   model=model, role="You answer questions in Hindi")

team_leader = Team(
    name="Answer & Translation Team",
    members=[eng_agent, chi_agent, hindi_agent],
    model=model,
    markdown=True,
    show_members_responses=True,
    instructions="""All member agents must respond to answer the query in their specific language.
Do not route to just one agent.
Output the response of all agents.""",
)

team_leader.print_response("What is the Capital of India?")
```

<div align="center">

| Piece | Explanation |
|:---|:---|
| `role=...` | What **each member** is responsible for |
| `Team(members=[...])` | Groups the agents under a **team leader** |
| `show_members_responses=True` | Shows **each member's own answer** |
| `instructions=...` | Forces the leader to use **every** member instead of routing to one |

</div>

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 💾 8. Agents with Memory

Memory lets an agent **remember the conversation and the user** between messages, and even between runs, by storing data in a local **SQLite** database.

```python
from agno.agent import Agent
from agno.models.groq import Groq
from dotenv import load_dotenv
from agno.db.sqlite import SqliteDb
from rich.pretty import pprint

load_dotenv()

db = SqliteDb(db_file="agno.db")

def build_agent():
    return Agent(
        db=db,
        model=Groq(id="openai/gpt-oss-20b"),
        markdown=True,
        add_history_to_context=True,
        update_memory_on_run=True,
        add_memories_to_context=True,
    )

agent = build_agent()

user_id = "user@example.com"      # use a unique ID for each user

agent.print_response("I am Sayan & I am a ML Engineer.", user_id=user_id)
agent.print_response("Who am I?", user_id=user_id)

memories = agent.get_user_memories(user_id=user_id)

print("MEMORIES: ")
pprint(memories)
```

<div align="center">

| Setting | What it does |
|:---|:---|
| `db=SqliteDb(db_file="agno.db")` | **Stores** sessions and memories in a local file |
| `add_history_to_context=True` | Adds **earlier messages** of the conversation (short-term memory) |
| `update_memory_on_run=True` | **Creates or updates** user memories after each run (long-term memory) |
| `add_memories_to_context=True` | Gives the model the **stored memories** when it answers |
| `user_id=...` | Keeps **each person's memories separate** |
| `agent.get_user_memories(...)` | **Reads back** what the agent has remembered |

</div>

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#ede9fe','primaryBorderColor':'#7c3aed','lineColor':'#0d9488','fontSize':'15px'}}}%%
flowchart LR
    A(["💬 Message 1<br/>I am Sayan, an ML Engineer"]) --> B["🧠 Agent"] --> C[("💾 SQLite<br/>memories")]
    D(["💬 Message 2<br/>Who am I?"]) --> B
    C -- "memories added to context" --> B
    B --> E(["✅ You are Sayan, an ML Engineer"])
    style C fill:#dcfce7,stroke:#22c55e
    style E fill:#bbf7d0,stroke:#22c55e
```

> [!CAUTION]
> Use a placeholder or a generated ID for `user_id`, **not your real email address**, in code you publish.

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🎬 9. YouTube Video Analyzer

An agent that **reads a YouTube video and summarizes it.** The notes list this as a course topic without code, so the snippet below is an **illustrative sketch** using Agno's YouTube tool.

```python
from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.youtube import YouTubeTools
from dotenv import load_dotenv

load_dotenv()

agent = Agent(
    model=Groq(id="openai/gpt-oss-20b"),
    tools=[YouTubeTools()],
    markdown=True,
    instructions=["Use the YouTube tool to read the video, then give a short summary and the key points."],
)

agent.print_response("Summarize this video: <YOUTUBE_URL>")
```

<div align="center">

| Step | What happens |
|:---:|:---|
| **1** | The user gives a **video link** |
| **2** | The **YouTube tool** fetches the video's data, such as captions |
| **3** | The **LLM** summarizes it into key points |

</div>

> [!NOTE]
> This sketch may need extra packages (for example a transcript library). Install whatever the import error asks for, and check the Agno docs for the current tool options.

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🌐 10. Deploy an Agent with Streamlit

**Streamlit** turns a Python script into a web app, so anyone can use your agent from a browser. The notes list this as a course topic without code, so this is an **illustrative sketch.**

```python
# app.py
import streamlit as st
from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.duckduckgo import DuckDuckGoTools
from dotenv import load_dotenv

load_dotenv()

@st.cache_resource
def get_agent():
    return Agent(
        model=Groq(id="openai/gpt-oss-20b"),
        tools=[DuckDuckGoTools()],
        markdown=True,
        instructions="You are a helpful and Expert Travel Agent",
        add_datetime_to_context=True,
    )

st.title("🧳 Travel Agent")
query = st.text_input("Ask me anything about travel")

if st.button("Ask") and query:
    with st.spinner("Thinking..."):
        response = get_agent().run(query)
    st.markdown(response.content)
```

```bash
streamlit run app.py
```

<div align="center">

| Step | What to do |
|:---:|:---|
| **1** | Wrap the agent in a Streamlit script (`app.py`) |
| **2** | Test it locally with `streamlit run app.py` |
| **3** | Push the code to GitHub (without `.env`) |
| **4** | Host it, for example on **Streamlit Community Cloud**, and add `GROQ_API_KEY` as a **secret** |

</div>

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 📌 Quick Summary

```mermaid
mindmap
  root((Agentic AI))
    Idea
      Works on its own
      Goal driven
      Minimal human input
    Agent parts
      Brain LLM
      Tools
      Memory
    Workflows
      Prompt chaining
      Parallelization
      Routing
      Orchestrator
      Evaluator optimizer
    Frameworks
      LangGraph
      AutoGen
      LlamaIndex
      CrewAI
      Agno
    No code
      n8n
      LangFlow
      AutoGen Studio
    Built with Agno
      Travel agent
      Finance agent
      Team of agents
      Agent with memory
```

## 🔗 Further Reading

<div align="center">

| 📖 Resource | Link |
|:---|:---|
| **Agno documentation** | [docs.agno.com](https://docs.agno.com) |
| **Groq console** (API keys) | [console.groq.com](https://console.groq.com) |
| **Building effective agents** (Anthropic) | [anthropic.com/research/building-effective-agents](https://www.anthropic.com/research/building-effective-agents) |
| **Streamlit docs** | [docs.streamlit.io](https://docs.streamlit.io) |
| **Source code** | [github.com/sayan629/AI_ML_python](https://github.com/sayan629/AI_ML_python) |

</div>

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🙋 Author

**Sayan Pal**

<div align="center">

| 🔗 Profile | Link |
|:---|:---|
| **LinkedIn** | [linkedin.com/in/sayanpal04](https://www.linkedin.com/in/sayanpal04/) |
| **GitHub** | [github.com/sayan629](https://github.com/sayan629) |

</div>

<br/>

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0d9488,50:7c3aed,100:f97316&height=140&section=footer" width="100%"/>

### ✍️ Made with ❤️ by **Sayan Pal**

<a href="https://www.linkedin.com/in/sayanpal04/">
  <img src="https://img.shields.io/badge/Connect%20on%20LinkedIn-Sayan%20Pal-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/>
</a>

<br/><br/>

<sub>⭐ If these notes helped you, drop a star on the repo and share it with a friend!</sub>

</div>
