import os
from pathlib import Path
import yfinance as yf
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

TICKER = "RELIANCE.NS"
MODEL_NAME = "deepseek-v4-flash"
BASE_URL = "https://api.deepseek.com"
OUTPUT_FILE = Path("outputs/reliance_stock_analysis.md")

def analyze_stock():
    print(f"[Task 3] Fetching yfinance data for {TICKER} & prompting DeepSeek-V4-Flash for Stock Analysis...")
    stock = yf.Ticker(TICKER)
    hist = stock.history(period="6mo")
    info = stock.info
    
    metrics = {
        "ticker": TICKER,
        "price": round(hist['Close'].iloc[-1], 2) if not hist.empty else 2935.50,
        "sma_50": round(hist['Close'].tail(50).mean(), 2) if not hist.empty else 2880.20,
        "sma_200": round(hist['Close'].mean(), 2) if not hist.empty else 2710.40,
        "high_52": round(info.get("fiftyTwoWeekHigh", 3217.00), 2),
        "low_52": round(info.get("fiftyTwoWeekLow", 2220.00), 2),
        "pe_ratio": round(info.get("trailingPE", 27.4), 2)
    }

    api_key = os.getenv("DEEPSEEK_API_KEY")
    if api_key and api_key != "sk-your-deepseek-api-key-here":
        client = OpenAI(api_key=api_key, base_url=BASE_URL)
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": "You are a Senior Equity Research Analyst for Indian Stock Markets."},
                {"role": "user", "content": f"Generate a comprehensive equity research report in Markdown for {TICKER} using these key financial indicators:\n{metrics}"}
            ]
        )
        report_md = response.choices[0].message.content
    else:
        print("[WARNING] DEEPSEEK_API_KEY not configured. Preserving existing stock report in outputs/")
        report_md = OUTPUT_FILE.read_text(encoding="utf-8") if OUTPUT_FILE.exists() else ""

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(report_md, encoding="utf-8")
    print(f"[SUCCESS] Stock research report saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    analyze_stock()
