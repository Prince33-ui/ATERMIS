# 🏥 Medical Chatbot - Interactive Frontend

## Overview
This is an interactive Streamlit web interface for your Medical Healthcare Chatbot powered by MedGemma and RAG (Retrieval Augmented Generation).

## Features
✨ **Interactive Chat UI** - Clean, modern interface for asking medical questions  
🦙 **Multiple Models** - Switch between MedGemma 4B (faster) and 27B (more accurate)  
📚 **Source Retrieval** - See which medical documents were used for each answer  
💬 **Chat History** - Maintains conversation history during your session  
⚙️ **Settings Panel** - Model selection and important disclaimers  
📱 **Responsive Design** - Works on desktop and tablet

## Prerequisites

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Ollama Setup
The app requires **Ollama** running locally with the MedGemma model:

1. **Download Ollama** from https://ollama.ai
2. **Pull the MedGemma model**:
   ```bash
   ollama pull medgemma
   ```
   (Optional) For better accuracy:
   ```bash
   ollama pull medgemma:27b
   ```
3. **Start Ollama** (it runs in the background by default)

### 3. FAISS Index
Make sure the `faiss_index/` folder exists with your pre-built vector index. If not, run:
```bash
python ingest.py
```

## Running the Frontend

### Option 1: Windows Batch Script (Easiest)
Double-click `run.bat` in the project folder.

### Option 2: Command Line
```bash
streamlit run app.py
```

### Option 3: PowerShell
```powershell
python -m streamlit run app.py
```

The app will open at **http://localhost:8501** in your default browser.

## Usage Guide

### Chat Interface
1. **Select a model** from the sidebar (default: MedGemma 4B)
2. **Type your question** in the chat input box
3. **Press Enter** or click Send
4. **View the answer** and click "📚 Retrieved Sources" to see which documents were used

### Example Questions
- "What are the symptoms of diabetes?"
- "How can I prevent flu?"
- "Tell me about hypertension"
- "What precautions should I take for COVID-19?"

### Features
- **Clear History**: Reset the chat and start fresh
- **Example Questions**: Get suggestions for what to ask
- **Model Selection**: Switch models in the sidebar
- **Source Expansion**: Click to see retrieved medical documents

## Troubleshooting

### ❌ "Model not found" error
```
Solution: Make sure Ollama is running
ollama serve
```

### ❌ "FAISS index not found"
```
Solution: Run the ingest script first
python ingest.py
```

### ❌ Connection refused / Ollama not running
```
Solution: Start Ollama
ollama serve
(or just open the Ollama app on macOS/Windows)
```

### ❌ Streamlit not installed
```
Solution: Install dependencies
pip install -r requirements.txt
```

### 🟡 Slow responses
- This is normal for first-time model runs or large models
- Try the 4B model (medgemma) for faster responses
- Ensure your system has adequate RAM (8GB+ recommended)

## Project Structure
```
project/
├── app.py                    # 🎨 Streamlit frontend (NEW)
├── chatbot.py               # Command-line chatbot
├── rag_pipeline.py          # RAG chain setup
├── ingest.py                # Data ingestion & FAISS indexing
├── main.py                  # Main entry point
├── requirements.txt         # Python dependencies
├── run.bat                  # Windows launcher (NEW)
├── .streamlit/              # Streamlit config (NEW)
│   └── config.toml
├── data/                    # CSV datasets
│   ├── dataset.csv
│   ├── symptom_Description.csv
│   ├── symptom_precaution.csv
│   └── Symptom_severity.csv
└── faiss_index/             # FAISS vector database
    └── index.faiss
```

## Important Disclaimer ⚠️

**This tool is for INFORMATIONAL PURPOSES ONLY.**

It is NOT a substitute for professional medical advice, diagnosis, or treatment.

**Always consult a licensed healthcare provider for medical concerns.**

The AI may make mistakes or provide incomplete information. Use this tool as a reference guide only.

## Performance Tips

### For Better Speed:
- Use **medgemma** (4B) instead of medgemma:27b
- Ensure Ollama is warm (already running a model)
- Use GPU acceleration if available (check Ollama settings)

### For Better Accuracy:
- Use **medgemma:27b** if your system supports it
- Ask specific, clear questions
- Review retrieved sources to verify information

## Extending the Frontend

### Add Custom Styling
Edit `.streamlit/config.toml` to change colors, fonts, and layout

### Add More Features
- Integration with medical APIs
- File upload for document analysis
- Export chat history as PDF
- Dark mode theme

### Connect to Different LLMs
Modify `rag_pipeline.py` to use:
- Local models via LLaMA.cpp
- OpenAI GPT (requires API key)
- Other Ollama models

## Support
For issues or improvements, check:
- [Streamlit Documentation](https://docs.streamlit.io)
- [Ollama GitHub](https://github.com/ollama/ollama)
- [LangChain Documentation](https://python.langchain.com)

---

**Last Updated**: 2024  
**Status**: ✅ Production Ready
