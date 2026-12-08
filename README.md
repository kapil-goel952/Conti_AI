<!-- ===================== HEADER ===================== -->

<div align="center">

# ✦ ContiAI

### Your space to think, build, learn, and explore.

<img src="https://readme-typing-svg.demolab.com?font=Space+Grotesk&weight=600&size=22&pause=1100&color=55E6FF&center=true&vCenter=true&width=620&lines=An+AI-powered+chat+workspace;Built+with+Python+%2B+Streamlit;Powered+by+the+OpenAI+API;Ideas+in.+Possibilities+out." alt="ContiAI animated tagline">

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit">
  <img src="https://img.shields.io/badge/OpenAI_API-412991?style=for-the-badge&logo=openai&logoColor=white" alt="OpenAI API">
</p>

<p>
  <img src="https://img.shields.io/badge/Interface-Neon%20Midnight-5577FF?style=flat-square" alt="Neon Midnight interface">
  <img src="https://img.shields.io/badge/Deployment-Streamlit%20Community%20Cloud-FF4B4B?style=flat-square&logo=streamlit&logoColor=white" alt="Streamlit Community Cloud">
</p>

<a href="https://contiaigit-2.streamlit.app/">
  <img src="https://img.shields.io/badge/🚀_Launch_ContiAI-Open%20Live%20App-5577FF?style=for-the-badge" alt="Launch ContiAI">
</a>

</div>

---

## 🌌 About ContiAI

**ContiAI** is a lightweight AI chat application built with **Python**, **Streamlit**, and the **OpenAI Python SDK**. It provides a clean chat workspace where you can ask questions, explore ideas, work through technical concepts, and get AI-generated responses.

The interface uses a custom *Midnight Neon* visual theme, with a sidebar for conversation controls and a chat area for interacting with the model.

> This is a learning project focused on bringing together a Python application, an AI API, session-based chat history, and a deployed web interface.

## ✨ Features

| Feature | What it does |
|---|---|
| 💬 Interactive chat | Send prompts and view AI-generated replies in a chat interface |
| 🧠 Session conversation history | Keeps messages during the current Streamlit session |
| ⚡ Quick-start prompts | Start with suggestions for coding, learning, brainstorming, and writing |
| 🔄 Conversation controls | Start a new conversation or clear the current one |
| 📤 Conversation export | Download the current session as Markdown or JSON |
| 🎨 Custom interface | Midnight Neon theme with responsive layout styling |
| 🔐 API key configuration | Reads the API key from environment variables or Streamlit Secrets |
| ⚙️ Configurable model | Set the model through the `OPENAI_MODEL` environment variable |
| 🧠 Bounded context | Sends the latest 10 exchanges to the model while retaining the current session transcript in the UI |
| 🛡️ Resilient requests | Reuses the API client, applies timeouts/retries, and handles common API errors clearly |
| 🧪 Conversation helper tests | Tests bounded API history, role filtering, turn counts, and Markdown export formatting |
| 🔒 Response storage setting | Sends Responses API requests with `store=False` |
| ☁️ Online demo | Deployed on Streamlit Community Cloud |

## 🖥️ Live Demo

<div align="center">

### [Open ContiAI](https://contiaigit-2.streamlit.app/)

Try the deployed application and start a conversation.

</div>

## 🧰 Tech Stack

- **Python** — application logic
- **Streamlit** — web app and interactive chat interface
- **OpenAI Python SDK** — API client and Responses API integration
- **HTML & CSS** — custom styling embedded in the Streamlit app
- **Streamlit Community Cloud** — deployment and hosting

## 📁 Project Structure

```text
Conti_AI/
├── main.py           # Streamlit application and chat logic
├── contiai_utils.py  # Conversation history and export helpers
├── tests/
│   └── test_contiai_utils.py # Unit tests for conversation helpers
├── requirements.txt  # Python dependencies
├── .github/
│   └── workflows/
│       └── validate.yml # Python 3.11/3.12, tests, syntax, and dependency checks
├── .gitignore        # Excludes local secrets and environment files
└── README.md         # Project documentation
```

For local development, create your Streamlit secrets file (it is intentionally not committed):

```text
.streamlit/
└── secrets.toml
```

## 🚀 Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/kapil-goel952/Conti_AI.git
cd Conti_AI
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure your OpenAI API key

The application checks for `OPENAI_API_KEY` in environment variables first, then in Streamlit Secrets.

**Option A — Streamlit Secrets (recommended for local Streamlit use)**

Create `.streamlit/secrets.toml` in the project directory:

```toml
OPENAI_API_KEY = "your_openai_api_key"
```

**Option B — Environment variable**

PowerShell:

```powershell
$env:OPENAI_API_KEY = "your_openai_api_key"
```

Linux / macOS:

```bash
export OPENAI_API_KEY="your_openai_api_key"
```

**Optional model configuration**

The application reads the model name from `OPENAI_MODEL`. If it is not set, the code uses its configured default. Set this variable to a model available to your API project:

PowerShell:

```powershell
$env:OPENAI_MODEL = "your_available_model"
```

Linux / macOS:

```bash
export OPENAI_MODEL="your_available_model"
```

Never commit API keys or your `.streamlit/secrets.toml` file to GitHub.

### 5. Start the app

```bash
streamlit run main.py
```

Streamlit will print a local address, usually [http://localhost:8501](http://localhost:8501).

## ☁️ Deployment

ContiAI is deployed using **Streamlit Community Cloud**.

To deploy your own copy:

1. Fork or push the repository to your GitHub account.
2. Open [Streamlit Community Cloud](https://share.streamlit.io/).
3. Create an app and select your repository and branch.
4. Set the main file path to `main.py`.
5. Open the app's **Settings → Secrets** and add:

   ```toml
   OPENAI_API_KEY = "your_openai_api_key"
   ```

6. Deploy the app.

You can also set `OPENAI_MODEL` in the app's environment configuration if you want to use a different model supported by your API account.

## 🔒 Security Notes

- Keep API keys out of source code and version control.
- Store the key in Streamlit Secrets for deployed apps.
- Keep `.streamlit/secrets.toml` and local environment files out of Git.
- If an API key is accidentally exposed, revoke it and create a replacement.

The repository's `.gitignore` already excludes `.streamlit/secrets.toml`, `.env`, and `.env.*`.

## 🧭 Current Scope & Limitations

- Conversation history is held in Streamlit session state; it is not a permanent chat archive or database. Export downloads only the current session transcript.
- The app requires a valid OpenAI API key and access to the configured model.
- API usage may incur charges according to the account's API pricing and usage limits.
- There is currently no user login, database, or cross-session conversation storage.

## 🔮 Possible Next Improvements

- [ ] Add persistent conversation storage.
- [x] Add Markdown and JSON conversation export and download.
- [ ] Add model selection in the interface.
- [ ] Add user preferences for the chat experience.
- [ ] Improve automated tests and error reporting.
- [ ] Add richer input support where appropriate.

## 🎯 Learning Goals

ContiAI is a practical project for learning how to:

- Build an interactive Python web application.
- Integrate an external AI API using the OpenAI SDK.
- Manage API credentials without hardcoding secrets.
- Maintain conversation state in Streamlit.
- Customize a web interface with CSS.
- Deploy a Python application online.

## 👨‍💻 Author

<div align="center">

**Kapil Goel**

Student · Aspiring Software Developer · Curious Builder

<a href="https://github.com/kapil-goel952">
  <img src="https://img.shields.io/badge/GitHub-kapil--goel952-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub profile">
</a>

</div>

---

<div align="center">

**If you find this project interesting, consider giving it a ⭐**

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:070B18,50:263D83,100:55E6FF&height=115&section=footer" width="100%" alt="ContiAI footer">

</div>
