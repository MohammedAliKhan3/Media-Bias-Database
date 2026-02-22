import os
import time
import feedparser
from bs4 import BeautifulSoup # Ensure you pip install beautifulsoup4
from flask import Flask, render_template, request, redirect, url_for
from google import genai
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)

# --- CONFIGURATION ---
SUPABASE_URL = os.environ.get("SUPABASE_URL")
SUPABASE_KEY = os.environ.get("SUPABASE_KEY")
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

API_KEY = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=API_KEY)
# Use 'gemini-flash-latest' to fix the 404 NOT_FOUND error
MODEL_ID = "gemini-flash-latest" 

RSS_FEEDS = {
    "The Hindu": "https://www.thehindu.com/news/national/feeder/default.rss",
    "Indian Express": "https://indianexpress.com/section/india/feed/",
    "NDTV": "https://feeds.feedburner.com/ndtvnews-top-stories",
    "TOI": "https://timesofindia.indiatimes.com/rssfeeds/-2128936835.cms"
}

EXCLUDED_KEYWORDS = ['entertainment', 'bollywood', 'hollywood', 'movie', 'cinema', 'showbiz']

@app.route('/favicon.ico')
def favicon():
    return '', 204

def parse_gemini_output(text):
    result = {
        "label": "NOT BIASED",
        "confidence": 0,
        "explanation": "No explanation provided",
        "category": "General"
    }
    try:
        lines = text.strip().split('\n')
        for line in lines:
            if "|" in line:
                parts = line.split("|")
                for p in parts:
                    if "Label" in p: result["label"] = p.split(":")[-1].strip()
                    if "Confidence" in p: 
                        raw_conf = p.split(":")[-1].replace('%', '').strip()
                        result["confidence"] = int(raw_conf) if raw_conf.isdigit() else 0
            if "Reason:" in line: result["explanation"] = line.split("Reason:")[-1].strip()
            if "Category:" in line: result["category"] = line.split("Category:")[-1].strip()
    except:
        pass
    return result

def get_gemini_analysis(title, summary, retries=3):
    prompt = f"""
    ROLE: Lead Media Bias Auditor.
    TASK: Analyze bias based on Tone, Framing, Viewpoints, Language, Persuasion.
    
    OUTPUT FORMAT (STRICT):
    Label: [BIASED/NOT BIASED] | Confidence: <0-100>
    Reason: <very short explanation>
    Category: <Politics/Sports/World/Business/Cities>
    
    Article Title: {title}
    Summary: {summary}
    """
    for attempt in range(retries):
        try:
            # Using stable model to prevent NOT_FOUND errors
            response = client.models.generate_content(model=MODEL_ID, contents=prompt, config={'temperature': 0})
            return parse_gemini_output(response.text)
        except Exception as e:
            if "429" in str(e):
                time.sleep((attempt + 1) * 30) # Quota delay
            else:
                print(f"Gemini Error: {e}")
                return None
    return None

@app.route('/')
def index():
    try:
        response = supabase.table("news_bias").select("*").order("created_at", desc=True).limit(50).execute()
        data = response.data
    except Exception as e:
        print(f"Fetch Error: {e}")
        data = []
    return render_template('index.html', articles=data)

@app.route('/scrape', methods=['POST'])
def scrape():
    for source_name, feed_url in RSS_FEEDS.items():
        print(f"Fetching from {source_name}...")
        feed = feedparser.parse(feed_url)
        
        count = 0
        for entry in feed.entries:
            if count >= 2: break
            
            title = entry.get('title', 'N/A')
            
            # --- CLEANING LOGIC ---
            # Extract raw summary and strip HTML tags (removes those <a> tags)
            raw_summary = entry.get('summary', '') or entry.get('description', '')
            clean_summary = BeautifulSoup(raw_summary, "html.parser").get_text().strip()
            
            # Fallback if summary is truly "EMPTY" or missing
            if not clean_summary or clean_summary.lower() == 'empty':
                clean_summary = f"No detailed summary provided. Title Context: {title}"

            link = entry.get('link', '#')
            
            # Filter entertainment and old news
            pub_date = entry.get('published_parsed')
            if pub_date and pub_date.tm_year < 2020: continue
            content_text = (title + " " + clean_summary).lower()
            if any(word in content_text for word in EXCLUDED_KEYWORDS): continue

            # AI Analysis
            analysis = get_gemini_analysis(title, clean_summary)
            if not analysis: continue

            # Prepare Supabase Row
            row = {
                "title": title,
                "summary_media": clean_summary,
                "link": link,
                "source": source_name,
                "ai_label": analysis["label"],
                "ai_confidence": analysis["confidence"],
                "ai_explanation": analysis["explanation"],
                "category": analysis["category"]
            }

            try:
                # Upsert to prevent duplicates
                supabase.table("news_bias").upsert(row, on_conflict="link").execute()
            except Exception as e:
                print(f"Supabase Insert Error: {e}")
            
            count += 1
            time.sleep(12) # Safety delay
            
    return redirect(url_for('index'))

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=10000)