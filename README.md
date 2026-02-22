<div align="center">
  
  # 📊 Media Bias Dataset Builder
  
  [![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
  [![Flask](https://img.shields.io/badge/Flask-2.0+-green.svg)](https://flask.palletsprojects.com/)
  [![Gemini AI](https://img.shields.io/badge/Gemini-2.0%20Flash-orange.svg)](https://deepmind.google/technologies/gemini/)
  [![Supabase](https://img.shields.io/badge/Supabase-PostgreSQL-blue.svg)](https://supabase.com/)
  [![License](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

  <h3>⚡ Automated Pipeline for Detecting Media Bias in Indian News</h3>
  <p><i>Building high-quality datasets for training next-gen AI models</i></p>
  
  <img src="https://via.placeholder.com/800x400/1a1a2e/ffffff?text=Media+Bias+Detection+Pipeline" alt="Pipeline Visualization" width="800"/>
  
</div>

---

## 🌟 Overview

An intelligent, automated pipeline designed to **scrape**, **analyze**, and **label** media bias from major Indian news outlets. This tool builds a robust dataset for fine-tuning **MiniBERT** models to detect subtle political and editorial bias in news headlines.

### 🎯 Why This Matters
In an era of information overload, understanding media bias is crucial. This project democratizes access to bias analysis by:
- 🤖 Automating bias detection using cutting-edge AI
- 📊 Creating transparent, verifiable datasets
- 🔬 Enabling researchers to train custom bias-detection models

## 🔄 The Workflow
text
📰 RSS FEEDS     →     🤖 GEMINI AI     →     💾 SUPABASE     →     ✅ HUMAN VERIFICATION
(The Hindu, IE, (Bias analysis on (Structured data (Ground truth labels
NDTV, TOI) framing & tone) storage) for training)

text

### 📥 1. Scrape
- Fetches latest news from RSS feeds of **4 major Indian outlets**
- Sources: `The Hindu` • `Indian Express` • `NDTV` • `Times of India`

### 🧠 2. Analyze
- Uses **Google Gemini 2.0 Flash** to audit bias based on:
  - 🏷️ **Framing** (positive/negative/neutral)
  - 🎭 **Tone** (sensational/balanced/clinical)
  - ⚖️ **Loaded language** detection

### 💾 3. Store
- Automatically saves structured data to **Supabase (PostgreSQL)**
- Real-time synchronization & version control

### ✅ 4. Label
- Provides a custom dashboard for **human verification**
- Creates "Ground Truth" labels for training

---

## 🛠️ Tech Stack

| Component | Technology | Purpose |
|:---------:|:----------:|:--------|
| 🎨 Frontend | Bootstrap 5 + JavaScript | Interactive review dashboard |
| ⚙️ Backend | Flask (Python) | API & orchestration |
| 🤖 AI Engine | Google Gemini API | Bias analysis |
| 🗄️ Database | Supabase (PostgreSQL) | Data persistence |
| 📡 Scraper | feedparser | RSS feed parsing |
| 🚀 Deployment | Render.com | Cloud hosting |

---

## 📁 Project Structure

📦 media-bias-dataset-builder

├── 📄 app.py # Main Flask application + AI logic
├── 📁 templates/ # HTML dashboard for data review
├── 📄 Procfile # Configuration for Render.com deployment
├── 📄 requirements.txt # Python dependencies
└── 📄 README.md # You are here!

text

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- API keys for Gemini & Supabase

### Installation

1. **Clone the repo**
   ```bash
   git clone https://github.com/MohammedAliKhan3/Media-Bias-Database.git
   cd Media-Bias-Database
Create a .env file with your keys

env
GEMINI_API_KEY=your_gemini_api_key_here

SUPABASE_URL=your_supabase_project_url

SUPABASE_KEY=your_supabase_api_key

Install dependencies

bash

pip install -r requirements.txt
Run locally

bash

python app.py
Visit http://localhost:5000 in your browser

🎯 Goal: MiniBERT Training

The final output of this database will be used to fine-tune a BERT-based transformer model to detect subtle political and editorial bias in Indian news headlines and summaries.

text
📊 RAW DATA → 🏷️ AI LABELS → ✅ HUMAN VERIFICATION → 🤖 MINIBERT TRAINING
<div align="center">
⭐ Star this repo if you find it useful!
Report Bug ·
Request Feature

Built with ❤️ for transparent AI and fair media

</div> 
