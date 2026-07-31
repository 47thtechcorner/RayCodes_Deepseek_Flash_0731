import os
import json
import re
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

MODEL_NAME = "deepseek-v4-flash"
BASE_URL = "https://api.deepseek.com"
INPUT_FILE = Path("inputs/app_spec.json")
OUTPUT_FILE = Path("outputs/linear_analytics_dashboard.html")

def generate_dashboard():
    print("[Task 2] Reading app spec & prompting DeepSeek-V4-Flash to build full HTML Dashboard...")
    app_spec = json.loads(INPUT_FILE.read_text(encoding="utf-8")) if INPUT_FILE.exists() else {}
    
    api_key = os.getenv("DEEPSEEK_API_KEY")
    if api_key and api_key != "sk-your-deepseek-api-key-here":
        client = OpenAI(api_key=api_key, base_url=BASE_URL)
        prompt = f"""Build a complete, standalone, production-ready single-file HTML/CSS/JS dashboard based on this application specification.
Include embedded CSS for a dark Linear/Vercel design system, responsive metric grid, embedded Chart.js graphs, an interactive table, and a download report button link.
Return ONLY raw valid HTML code without markdown backticks.

Specification:
{json.dumps(app_spec, indent=2)}"""

        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": "You are a Principal Frontend UI Engineer specializing in dark-mode analytics dashboards."},
                {"role": "user", "content": prompt}
            ]
        )
        html_code = response.choices[0].message.content
        # Strip markdown fences if present
        html_code = re.sub(r"^```html\s*", "", html_code, flags=re.MULTILINE)
        html_code = re.sub(r"```$", "", html_code, flags=re.MULTILINE).strip()
    else:
        print("[WARNING] DEEPSEEK_API_KEY not configured. Preserving existing HTML dashboard in outputs/")
        html_code = OUTPUT_FILE.read_text(encoding="utf-8") if OUTPUT_FILE.exists() else ""

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(html_code, encoding="utf-8")
    print(f"[SUCCESS] Single-file HTML Dashboard saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    generate_dashboard()
