<div align="center">
  <a href="https://youtu.be/zHJKn-J2d5U">
    <img src="https://img.youtube.com/vi/zHJKn-J2d5U/0.jpg" alt="DeepSeek V4 Flash 0731 Update Destroys Pro For FREE (Benchmarks + Tests)">
  </a>
  <h3>📺 <a href="https://youtu.be/zHJKn-J2d5U">Watch the full tutorial on YouTube</a></h3>
</div>

# ⚡ DeepSeek V4 Flash Agentic Suite Tests

[![DeepSeek Model](https://img.shields.io/badge/DeepSeek-V4--Flash--0731-6366f1?style=for-the-badge&logo=openai)](https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731)
[![Python Version](https://img.shields.io/badge/Python-3.10%2B-06b6d4?style=for-the-badge&logo=python)](https://python.org)
[![Indian Stock API](https://img.shields.io/badge/Market_Data-yfinance-10b981?style=for-the-badge)](https://pypi.org/project/yfinance/)
[![License](https://img.shields.io/badge/License-MIT-f59e0b?style=for-the-badge)](LICENSE)

An enterprise-grade, lightweight multi-agent suite leveraging the public beta release of **DeepSeek-V4-Flash-0731** to execute autonomous system security auditing, real-time single-file HTML dashboard generation, and Indian stock financial analysis.

---

## 📂 Project Architecture

```
Deepseek Flash 0731/
├── .env                       # DeepSeek API Key configuration
├── requirements.txt           # Minimal python dependencies (openai, yfinance, pandas, python-dotenv)
├── inputs/                    # Rich input specification and telemetry data files
│   ├── enterprise_telemetry.json
│   └── app_spec.json
├── task1_report_gen.py        # Task 1: Enterprise AI Architecture Audit Generator (~40 lines)
├── task2_dashboard_gen.py     # Task 2: Pure Python HTML Dashboard Generator (~42 lines)
├── task3_stock_analysis.py    # Task 3: Indian Stock Analysis Engine (~45 lines)
├── outputs/                   # Directory where task output reports & HTML dashboard will be saved
└── README.md                  # Project documentation & local deployment guide
```

---

## 🚀 Quickstart & Setup Guide

### 1. Environment Installation
Clone the repository and install the lightweight Python dependencies using Windows PowerShell:

```powershell
pip install -r requirements.txt
```

### 2. Obtain & Configure DeepSeek API Key

1. Navigate to [https://platform.deepseek.com/api_keys](https://platform.deepseek.com/api_keys) in your web browser.
2. Sign in or register a new DeepSeek Developer account.
3. Click **"Create new API key"**, name your key, and copy the secret key string (`sk-...`).
4. Create a `.env` file in the root project directory and paste your API key:

```env
DEEPSEEK_API_KEY=sk-your-deepseek-api-key-here
```

---

## 💻 Running the Autonomous Tasks

Run any of the 3 lightweight task scripts directly from your PowerShell terminal:

```powershell
# Task 1: Generate AI System Architecture & Security Audit Report
python task1_report_gen.py

# Task 2: Compile Modern Single-File HTML Control Dashboard
python task2_dashboard_gen.py

# Task 3: Execute Reliance Industries (RELIANCE.NS) Indian Stock Analysis
python task3_stock_analysis.py
```

---

## 🏡 Full Local Model Deployment Guide (Hugging Face / vLLM / Ollama)

You can run the open-weights **DeepSeek-V4-Flash-0731** model fully locally without external API keys using Hugging Face, vLLM, or Ollama.

### Option A: Hugging Face Transformers (`transformers`)

Official Weights: [`https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731`](https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731)

```python
from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

model_id = "deepseek-ai/DeepSeek-V4-Flash-0731"
tokenizer = AutoTokenizer.from_pretrained(model_id, trust_remote_code=True)
model = AutoModelForCausalLM.from_pretrained(
    model_id,
    torch_dtype=torch.bfloat16,
    device_map="auto",
    trust_remote_code=True
)

prompt = "Perform stock analysis on Tata Motors (TATAMOTORS.NS)."
inputs = tokenizer(prompt, return_tensors="pt").to("cuda")
outputs = model.generate(**inputs, max_new_tokens=512, temperature=0.7)
print(tokenizer.decode(outputs[0], skip_special_tokens=True))
```

### Option B: High-Throughput OpenAI-Compatible Server via vLLM

To spin up a local server compatible with the `openai` SDK:

```powershell
# Launch local vLLM OpenAI API endpoint on port 8000
python -m vllm.entrypoints.openai.api_server `
  --model deepseek-ai/DeepSeek-V4-Flash-0731 `
  --port 8000 `
  --tensor-parallel-size 1
```
*(Then simply set `base_url="http://localhost:8000/v1"` in `.env`)*


## 🎯 5 Real-World Use Cases

1. **Automated Cybersecurity Auditing**: Instantly analyze CI/CD pipelines and generate SOC2-compliant system vulnerability reports.
2. **Executive Telemetry Dashboards**: Compile zero-dependency, single-file HTML dashboards for instant browser viewing.
3. **Automated Equity Research**: Conduct real-time quantitative stock analysis on Indian NSE/BSE tickers using `yfinance`.
4. **Autonomous DevOps Scripting**: Leverage DeepSeek V4 Flash's 82.7 TerminalBench capability for bash/powershell automation.
5. **Codebase Refactoring Swarms**: Perform full-repository code audits using NL2Repo capabilities (54.2 score).

---

## 🔮 5 Future Feature Roadmap

1. **Multi-Ticker Comparative Screening**: Support portfolio-wide analysis across Nifty 50 stocks simultaneously.
2. **WebSocket Live Streaming**: Add real-time streaming telemetry updates into the HTML dashboard.
3. **Local vLLM Auto-Fallback**: Automatically route requests to local Hugging Face vLLM server if cloud API rate limits trigger.
4. **PDF / Docx Export Pipeline**: Direct conversion of markdown reports into print-ready PDF audit briefs.
5. **Interactive UI Filters**: Add client-side date range pickers and metric filters to the HTML dashboard.

---
*Built with DeepSeek-V4-Flash-0731 & Python.*

---

## 🔍 SEO & Related Keywords

`DeepSeek V4` `DeepSeek Flash 0731` `DeepSeek V4 Flash` `Open Source AI` `Python Multi-Agent` `Stock Analysis API` `yfinance Python` `Enterprise AI Auditing` `Single-File HTML Dashboard` `Hugging Face Transformers` `vLLM Deployment` `Ollama AI`

