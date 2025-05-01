# Project Echo

Project Echo is a conversational assistant powered by Streamlit, CrewAI and AutoGen.  
It enables real-time interactions via a user-friendly interface.

## 🚀 Getting Started

Follow these steps to set up and run the project locally.

### 1. Clone the Repository

```bash
git clone git@github.com:tpximpact/project-echo-ui.git
cd project-echo-ui
```

### 2. Create a Virtual Environment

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

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

google-generativeai and vertexai libraries are only needed if Gemini model is used either for the agents or chunking. The version that is deployed to the Azure Web App only uses Azure OpenAI LLM-s. Therefore, those two packages are not installed to shorten the deployment process.

### 4. Run the Streamlit App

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
      "args": ["run", "CrewAI.py", "--server.runOnSave", "true"]
    }
  ]
}

```

Now you can add breakpoints and debug the code.

---
