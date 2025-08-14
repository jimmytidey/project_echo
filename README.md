# Project Echo

Project Echo is a conversational assistant powered by Streamlit, CrewAI and AutoGen.  
It enables real-time interactions via a user-friendly interface.

Project Echo is made up of 3 demos:

- AutoGen - This is a virtual focus group that allows users to ask a panel of experts a question and have them discuss
- CrewAI - This allows users to ask a panel of experts a question and get independent responses
- FAQ - This allows users to ask a chat bot questions about a proposed development to insights into the documentation

## 🚀 Getting Started

Follow these steps to set up and run the project locally.

### 1. Create an SSH Key Pairing (Your Machine + Github Pairing)

If you want to use the TPX Impact organisation repos on Github you need to use the SSH protocol to authenticate and connect to the TPX Github repos.

Github has easy to follow documentation with step-by-step instructions. Follow the steps [here](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/about-ssh) to create an SSH key on your TPX machine and add the public key to your Github SSH keys.

### 2. Clone the Repository

After you've generated your SSH key and added your public key to your Github keys, you can clone the repo by running the below command. It is recommended that you run the command within a local repo (folder) that you created for this project.

```bash
git clone git@github.com:tpximpact/project-echo-ui.git
```

After cloning, the new 'project-echo' folder will be created within your path and you can navigate to it by running the change directory command in your terminal.

```bash
cd project-echo-ui
```
### 3. Create a Virtual Environment

It’s strongly recommended to use a virtual environment.

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

google-generativeai and vertexai libraries are only needed if Gemini model is used either for the agents or chunking. The version that is deployed to the Azure Web App only uses Azure OpenAI LLM-s. Therefore, those two packages are not installed to shorten the deployment process.

The sqlite3-binary does not provide a wheel file for Macbooks with ARM64 chips. The good thing is that Macs come with a modern version of Sqlite built into Python so we don't need to install it.

### 5. Run the Streamlit App

Use the following command to launch the app in your browser.

```bash
streamlit run Home.py --server.runOnSave true
```

---

## 🛠️ Requirements

- Python 3.12
- Streamlit
- CrewAI
- AutoGen

---

## Environment Variables

Create a `.env` file in the root and add:

```
AZURE_API_KEY=your-azure-api-key
AZURE_API_BASE=your-azure-api-base
AZURE_API_VERSION=your-azure-api-version
AZURE_MODEL_NAME=your-azure-model-name
```

You can use the file `.env.example`.

For development of the POC we are using the [tpx-playground-echo](https://portal.azure.com/#@tpximpact.com/resource/subscriptions/f6778ba3-3d90-4828-ade5-974b3a1da918/resourceGroups/RG-IAC-TPX-AI-PLAYGROUND-ECHO-DEV/providers/Microsoft.CognitiveServices/accounts/tpx-playground-echo/overview) resource group:

- You can find the api key and base within the Resource Management menu.
- You can open the resource group's Azure AI Foundry page and navigate to deployments to find the name and the model version of the deployed models.

If you don't have access to TPX Azure and the resource group you'll have to request it. A key contact for this, at the time of writing this document, is Duncan Heron.

Additional environment variables for OpenAI LLM and Gemini LLM:

```
GEMINI_API_KEY=your-gemin-api-key
OPENAI_API_KEY=your-openai-api-key
```

---

## Debug

You can debug the application locally using the vscode. On the left side menu, click on `Run and Debug`, then create a new debug configuration (`launch.json`) with the following content:

```
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Python:Streamlit",
      "type": "debugpy",
      "request": "launch",
      "module": "streamlit",
      "args": ["run", "Home.py", "--server.runOnSave", "true"]
    }
  ]
}

```

Now you can add breakpoints and debug the code.

---

## Project Structure

```
project-echo-ui
├── Home.py                                             # Home page of web app with sidebar formatting
├── README.md
├── assets                                                            # Logos and pictures for web app
├── knowledge
│   ├── aesthetic_markdown                                # Pdf contents extracted into markdown files
│   ├── aesthetic_raw                     # Pdfs about the look of the village, including design codes
│   ├── aesthetic_semantic_chunks                                   # Markdown files split into chunks
│   │   └── index.md                          # Index file contains filepaths for chunks and a summary
│   ├── future_resident_markdown
│   ├── future_resident_raw               # Pdfs for future residents - why someone would want to move
│   ├── future_resident_semantic_chunks
│   │   └── index.md
│   ├── local_plan_raw                                      # Pdfs about local policies and strategies
│   ├── local_plan_semantic_chunks
│   │   └── index.md
│   ├── neighbourhood_plan_raw                                                # Neighbourhood plan pdf
│   ├── neighbourhood_plan_semantic_chunks
│   │   └── index.md
│   ├── nppf_raw # National policies (NPPF) pdf
│   ├── nppf_semantic_chunks
│   │   └── index.md
│   ├── planning_application_images          # Images extracted from the planning_application_raw pdfs
│   │   └── images_index.md          # Contains filepath for each image and a description of the image
│   ├── planning_application_raw                      # Pdfs with planning application and assessments
│   ├── planning_application_semantic_chunks
│   │   └── index.md
│   ├── public_comments_markdown
│   ├── public_comments_raw                                     # Responses from public about proposal
│   └── public_comments_semantic_chunks
│   │   └── index.md
│   ├── images_indexer.py                                           # Logic to produce images_index.md
│   ├── markdown_chunker_tests.py
│   ├── markdown_indexer.ipynb                                       # For running markdown_indexer.py
│   ├── markdown_indexer.py                  # Logic to produce index.md files for each knowledge base
│   ├── markdown_semantic_chunker.ipynb                     # For running markdown_semantic_chunker.py
│   ├── markdown_semantic_chunker.py                                         # Logic to produce chunks
│   ├── pdf_to_images.ipynb                       # For running pdf_to_images.py and images_indexer.py
│   ├── pdf_to_images.py        # Extract images from pdfs and output in knowledge base _images folder
│   ├── pdf_to_markdown.ipynb                                         # For running pdf_to_markdown.py
│   ├── pdf_to_markdown.py                        # Logic for converting pdfs to md files for chunking
├── output                                                           # Outputs from crewai and autogen
├── pages                                                                              # Frontend code
│   ├── AutoGen.py
│   ├── CrewAI.py
│   └── FAQ.py
├── requirements.txt
├── research_notes.md
└── src                                                                                 # Backend code
    ├── autogen
    │   ├── agents.py           # Produces persona agents and their prompts based on what is in config
    │   ├── config.py                             # Configure persona agents and their knowledge bases
    │   ├── context.py                                # Librarian agent gathers context for each agent
    │   └── group_chat_manager.py                # Create group chat with moderator and persona agents
    ├── crew_ai
    │   ├── config
    │   │   ├── agents.yaml                                      # Configure agents and their personas
    │   │   └── tasks.yaml                                         # Configure tasks and assign agents
    │   ├── crew.py                                                    # Add knowledge and create crew
    │   └── crew_context.py                        # Librarian agent gathers context based on question
    └── faq
        ├── config.py       # Configure what knowledge bases to use and how many docs + custom prompts
        ├── faq.py                              # Put prompt together with context and ask Azure model
        └── faq_context.py       # Librarian gathers context based on question for each knowledge base
```

---

## Updating the Knowledge Base

### Adding to an existing knowledge base

If you wish to add additional documents to an existing knowledge base (e.g. aesthetic).

1. Add the new documents `knowledge/aesthetic_raw`
2. Ensure you have a `GEMINI_API_KEY`, `OPENAI_API_KEY` and `GOOGLE_CLOUD_PROJECT` in `.env`
3. Install packages `pip install google-generativeai==0.8.5 vertexai==1.71.1`
4. Open `pdf_to_markdown.ipynb` update `input_dir` to `Path("aesthetic_raw")` and `output_dir` to `Path("aesthetic_markdown")` and run this.
5. Open `markdown_chunker.ipynb` update `input_dir` to `Path("aesthetic_markdown")` and `output_dir` to `Path("aesthetic_semantic_chunks")` and run this.
6. Open `markdown_indexer.ipynb` update `indexer.index_markdown_folder(Path("aesthetic_semantic_chunks"))`

### Creating a new knowledge base

If you wish to create a new knowledge base (e.g. new_kb).

1. Create a new folder `knowledge/new_kb_raw`
2. Ensure you have a `GEMINI_API_KEY`, `OPENAI_API_KEY` and `GOOGLE_CLOUD_PROJECT` in `.env`
3. Install packages `pip install google-generativeai==0.8.5 vertexai==1.71.1`
4. Open `pdf_to_markdown.ipynb` update `input_dir` to `Path("new_kb_raw")` and `output_di`r to `Path("new_kb_markdown")` and run this.
5. Open `markdown_chunker.ipynb` update `input_dir` to `Path("new_kb_markdown")` and `output_dir` to `Path("new_kb_semantic_chunks")` and run this.
6. Open `markdown_indexer.ipynb` update `indexer.index_markdown_folder(Path("new_kb_semantic_chunks"))`
7. Adding the new knowledge as context:

- Autogen: To add the new knowledge base to agents context go to `src/autogen/config.py` and update the `AGENT_KB_CONFIG`

```python
AGENT_KB_CONFIG = {
    "AestheticAdvisor": {
        "aesthetic": {
            "n_docs": 20,
        },
        "new_kb": {
            "n_docs": 15,
            "custom_prompt": "Some specific prompt for this kb to give librarian"
        },
    },
}
```

- FAQ: To add the new knowledge base to the context go to `src/faq/config.py` and update the `KB_CONFIG`

### Adding more images

Currently there is only images from the planning application knowledge base. If you wish to add images from other knowledge bases in the future (e.g. aesthetic).

1. Ensure you have a `GEMINI_API_KEY` and `GOOGLE_CLOUD_PROJECT` in `.env`
2. Install packages `pip install google-generativeai==0.8.5 vertexai==1.71.1`
3. Open `pdf_to_images.ipynb` update `input_dir` to `Path("aesthetic_raw")` and `output_dir` to `Path("aesthetic_images")` and run both cells.
4. Adding the new images as context:

- Autogen: To add the new images to the agents context go to `src/autogen/config.py` and update the `AGENT_KB_CONFIG`

```python
AGENT_KB_CONFIG = {
    "ImageAdvisor": {
        "planning_application_images": {
            "custom_prompt": "No logos or stock looking photos. Only informative images.",
            "n_docs": 5,
        },
        "aesthetic_images": {
            "custom_prompt": "No logos or stock looking photos. Only informative images.",
            "n_docs": 5,
        },
    },
}
```

- FAQ: To add the new images to the context go to `src/faq/config.py` and update the `KB_CONFIG`
