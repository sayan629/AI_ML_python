::: {align="center"}
# ✨ Gemini APIs

### Build AI Applications with Python, OpenAI API & Google Gemini

```{=html}
<p>
```
`<img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">`{=html}
`<img src="https://img.shields.io/badge/OpenAI-API-412991?style=for-the-badge&logo=openai&logoColor=white" alt="OpenAI API">`{=html}
`<img src="https://img.shields.io/badge/Google-Gemini-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white" alt="Gemini API">`{=html}
`<img src="https://img.shields.io/badge/Jupyter-Notebook-F37626?style=for-the-badge&logo=jupyter&logoColor=white" alt="Jupyter Notebook">`{=html}
```{=html}
</p>
```
**Text Generation · Vision · AI Assistant · Summarization · Image
Generation & Editing**
:::

------------------------------------------------------------------------

::: {align="center"}
**Build AI applications with Google Gemini API, Python, and local FLUX
models.**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Gemini
API](https://img.shields.io/badge/Google-Gemini%20API-8E75B2?logo=googlegemini&logoColor=white)](https://ai.google.dev/gemini-api/docs)
[![Jupyter](https://img.shields.io/badge/Jupyter-Lab-F37626?logo=jupyter&logoColor=white)](https://jupyter.org/)
[![Hugging
Face](https://img.shields.io/badge/Hugging%20Face-Diffusers-FFD21E?logo=huggingface&logoColor=black)](https://huggingface.co/docs/diffusers)
:::

```{=html}
<p align="center">
```
```{=html}
</p>
```
## Project overview

A hands-on JupyterLab project demonstrating how to use the **Google
Gemini API** with Python. The notebook covers text generation, system
instructions, mathematical problem solving, image understanding, an AI
personal assistant, and email summarization.

It also explores optional **local image generation and image editing**
using Hugging Face Diffusers and FLUX models.

## Features

### Google Gemini API

-   Configure and initialize the Gemini API client.
-   Generate text from prompts.
-   Guide responses with system instructions.
-   Explore mathematical reasoning and problem solving.
-   Understand images using Gemini vision capabilities.
-   Build a simple AI personal assistant.
-   Summarize email content.

### Local image generation and editing

-   Generate images locally with `FLUX.1-schnell`.
-   Experiment with image editing using a compatible FLUX Kontext model.
-   Save generated images in the `generated_images/` directory.

> **Important:** FLUX is not a Gemini model. FLUX workflows run
> separately through Hugging Face Diffusers, not through the Gemini SDK.
> Local inference uses your own hardware, memory, storage, and
> electricity. Review each model's license and access requirements
> before use.

## OpenAI APIs: notebook workflow

The project materials also include an `openai_api.ipynb` notebook and a
set of recorded walkthroughs covering practical use of OpenAI APIs. The
videos shown with the project are organized around the following
workflow:

1.  **Building with OpenAI APIs** --- introduce the API workflow and
    prepare the notebook to make requests to an OpenAI model.
2.  **Working with Responses API** --- send a request to the Responses
    API and work with the model's returned response.
3.  **Parameters for text generation** --- explore how request
    parameters influence generated text and the model's output.
4.  **Roles in Responses API** --- understand how message roles and
    instructions provide context and guide the model's behavior.
5.  **Send image as input** --- provide an image with a prompt so a
    vision-capable model can analyze or interpret it.
6.  **AI personal assistant** --- combine instructions and user prompts
    to build a conversational assistant.
7.  **AI personal assistant (summarization)** --- extend the assistant
    workflow to summarize supplied content, including longer text such
    as email conversations.
8.  **Generate images (Responses API)** --- explore image generation
    through an API-driven prompt workflow.
9.  **Generate images with Image API** --- use the image-generation API
    workflow to create images from text prompts.
10. **Edit images with Image API** --- provide an existing image and an
    editing instruction to generate an updated visual result.

### Typical OpenAI API request flow

At a high level, the notebook demonstrates this sequence:

-   Load the API key securely from an environment variable.
-   Initialize the OpenAI Python client.
-   Choose the appropriate API capability for the task.
-   Prepare instructions, input text, optional image input, and
    generation parameters.
-   Send the request to the API.
-   Read and display the returned text, summary, or generated image.
-   Refine the prompt or parameters when another result is needed.

The exact request structure and supported parameters depend on the API
endpoint and model used in the notebook. Refer to the current [OpenAI
API documentation](https://platform.openai.com/docs) when updating model
names or code.

### OpenAI API and Gemini API are separate

OpenAI API examples use the OpenAI platform and its Python SDK. Gemini
examples use Google's Gemini API and Google Gen AI SDK. They have
separate API keys, client initialization, model identifiers, request
formats, and usage limits. Do not pass an OpenAI model name to the
Gemini client or a Gemini model name to the OpenAI client.

For current OpenAI setup and endpoint details, see the [OpenAI developer
documentation](https://platform.openai.com/docs). For Gemini setup, see
the [Gemini API documentation](https://ai.google.dev/gemini-api/docs).

## Technologies

| OpenAI Python SDK \| OpenAI Responses API and image API workflows \|
| OpenAI API \| Text generation, image input, assistant, summarization,
  image generation and editing \| Technology Purpose
  ------------------------------------
  ----------------------------------------- Python Main programming
  language Google Gen AI SDK (`google-genai`) Gemini API access Gemini
  API Text generation and image understanding Jupyter Notebook /
  JupyterLab Interactive development Python Dotenv Environment variable
  management Hugging Face Hub and Diffusers Local model access and
  pipelines PyTorch Model inference

## Project structure

``` text
Gemini-APIs/
│
├── gemini_api.ipynb
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── generated_images/
```

Your actual notebook or folder names may differ. Keep `.env` in the
project directory from which you launch JupyterLab, or adjust the
environment-loading path in the notebook.

## Requirements

-   A Python environment compatible with the installed Google Gen AI SDK
    and Diffusers packages.
-   Jupyter Notebook or JupyterLab.
-   A Gemini API key from Google AI Studio.
-   Internet access for Gemini API requests and model downloads.
-   For local FLUX image generation, a compatible GPU with sufficient
    VRAM and system RAM is strongly recommended.

## Installation

Open a terminal in your project directory and install the dependencies:

``` bash
pip install -r requirements.txt
```

If you do not have a requirements file yet, install the Gemini API
essentials:

``` bash
pip install -U google-genai python-dotenv requests Pillow
```

For optional local FLUX workflows, install the additional packages:

``` bash
pip install -U diffusers transformers accelerate safetensors sentencepiece huggingface_hub
```

Avoid unnecessary downgrades of PyTorch, Pillow, or Protobuf. Check your
current environment and install compatible versions only when required.
Restart the Jupyter kernel after package changes.

## Get a Gemini API key

1.  Open [Google AI Studio](https://aistudio.google.com/app/apikey).
2.  Sign in with your Google account.
3.  Create an API key.
4.  Store it in your local `.env` file.

Never publish your API key or commit it to GitHub.

## Environment variables

Create a file named `.env` in your project directory:

``` env
GEMINI_API_KEY=your_actual_gemini_api_key
```

The notebook can load the key with `python-dotenv`:

``` python
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env")

client = genai.Client(api_key=GEMINI_API_KEY)
```

An optional `.env.example` can be committed to GitHub. It must contain
placeholders only:

``` env
GEMINI_API_KEY=your_gemini_api_key_here
```

If you use gated Hugging Face models, configure a Hugging Face token
separately and only when needed:

``` env
HF_TOKEN=your_huggingface_token
```

Never put real credentials in `.env.example`.

## Run the notebook

1.  Open a terminal in the project directory.

2.  Activate the Python environment used by JupyterLab.

3.  Start JupyterLab:

    ``` bash
    jupyter lab
    ```

4.  Open the Gemini API notebook.

5.  Confirm `.env` is in the expected project directory.

6.  Run the cells in order.

7.  Start with Gemini text and vision exercises before attempting
    optional local model downloads.

## Model configuration

Keep Gemini text/vision models and local image models separate in your
notebook:

``` python
TEXT_MODEL = "your_available_gemini_model_id"

FLUX_MODEL_ID = "black-forest-labs/FLUX.1-schnell"
FLUX_EDIT_MODEL_ID = "black-forest-labs/FLUX.1-Kontext-dev"
```

Replace the Gemini placeholder with a model ID currently available to
your API project. Model identifiers and availability can change; verify
them in the [official Gemini API
documentation](https://ai.google.dev/gemini-api/docs) before making
requests.

The FLUX identifiers are Hugging Face model IDs, not Gemini model names.
Check their model cards and access conditions before downloading.

## API quota and image generation

Gemini API quotas depend on the model, project, account tier, and
current usage. A `429 RESOURCE_EXHAUSTED` response means a quota or rate
limit was exceeded. If an error reports a quota limit of zero for a
model, switching to another unverified model name is not a reliable fix.

Check the [Gemini API rate
limits](https://ai.google.dev/gemini-api/docs/rate-limits) and your
project's usage. This project uses Gemini for text generation and image
understanding; its optional image-generation examples use local
Diffusers pipelines instead of Gemini image-generation API calls.

## Optional: Hugging Face and local FLUX

The local image-generation workflow uses `FLUX.1-schnell` with Hugging
Face Diffusers.

-   [FLUX.1-schnell model
    card](https://huggingface.co/black-forest-labs/FLUX.1-schnell)
-   [FLUX.1-Kontext-dev model
    card](https://huggingface.co/black-forest-labs/FLUX.1-Kontext-dev)

Before downloading model weights:

1.  Check whether PyTorch detects a supported CUDA GPU.
2.  Check the GPU model and available VRAM.
3.  Check available system RAM and disk space.
4.  Review the model card and license.
5.  Follow any Hugging Face access or authentication requirements.

The editing model has separate requirements and licensing terms. Do not
assume it will run with the same hardware configuration as the
generation model.

## Security

Add these entries to `.gitignore`:

``` gitignore
.env
.env.*
!.env.example

__pycache__/
*.py[cod]
.ipynb_checkpoints/

.venv/
venv/
env/

.vscode/
.idea/

.DS_Store
Thumbs.db
```

Before pushing the project to GitHub, verify that `.env` is ignored:

``` bash
git check-ignore -v .env
```

Never commit API keys, access tokens, or other secrets. If a key is
accidentally exposed, revoke it and create a replacement.

## Troubleshooting

### `GEMINI_API_KEY not found`

-   Confirm that `.env` exists.
-   Check that the variable is spelled `GEMINI_API_KEY`.
-   Confirm that JupyterLab is running from the expected project
    directory.
-   Reload environment variables or restart the kernel after changing
    `.env`.

### `404 NOT_FOUND` or invalid model

-   Check the exact model ID.
-   Confirm that the model is available to your API project.
-   Consult the official Gemini API model documentation.

### `429 RESOURCE_EXHAUSTED`

-   Read the quota details in the error response.
-   Check the project's rate limits and usage.
-   Wait if the error is a temporary rate limit.
-   If the model's free-tier quota is zero, waiting may not make that
    model available on the free tier.

### FLUX runs out of memory

-   Check available GPU VRAM and system RAM.
-   Use supported memory-saving options or a smaller model suitable for
    your hardware.
-   Do not assume CPU offloading removes all RAM requirements.

### Package or kernel issues

-   Confirm that JupyterLab is using the intended Python environment.
-   Install packages into that environment.
-   Restart the kernel after package changes.
-   Avoid unnecessary package downgrades.

## Official documentation

-   [Google Gemini API
    documentation](https://ai.google.dev/gemini-api/docs)
-   [Google AI Studio API keys](https://aistudio.google.com/app/apikey)
-   [Gemini API rate
    limits](https://ai.google.dev/gemini-api/docs/rate-limits)
-   [Google Gen AI Python
    SDK](https://github.com/googleapis/python-genai)
-   [Hugging Face Diffusers
    documentation](https://huggingface.co/docs/diffusers)
-   [FLUX.1-schnell
    model](https://huggingface.co/black-forest-labs/FLUX.1-schnell)
-   [FLUX.1-Kontext-dev
    model](https://huggingface.co/black-forest-labs/FLUX.1-Kontext-dev)

------------------------------------------------------------------------

::: {align="center"}
### Created by [Sayan Pal](https://www.linkedin.com/in/sayanpal04/)

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect%20with%20Sayan%20Pal-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/sayanpal04/)

**If you find this project useful, feel free to explore it and connect
with me on LinkedIn.**
:::
