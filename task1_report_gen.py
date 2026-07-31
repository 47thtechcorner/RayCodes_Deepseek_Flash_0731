import os
import json
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

MODEL_NAME = "deepseek-v4-flash"
BASE_URL = "https://api.deepseek.com"
INPUT_FILE = Path("inputs/enterprise_telemetry.json")
OUTPUT_FILE = Path("outputs/tech_architecture_report.md")

def generate_report():
    print("[Task 1] Reading telemetry & prompting DeepSeek-V4-Flash for Security Audit...")
    telemetry_data = json.loads(INPUT_FILE.read_text(encoding="utf-8")) if INPUT_FILE.exists() else {}
    
    api_key = os.getenv("DEEPSEEK_API_KEY")
    if api_key and api_key != "sk-your-deepseek-api-key-here":
        client = OpenAI(api_key=api_key, base_url=BASE_URL)
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": "You are a Chief AI System Architect and Cybersecurity Officer."},
                {"role": "user", "content": f"Analyze this enterprise telemetry data and produce a comprehensive system architecture & security audit report in Markdown format:\n{json.dumps(telemetry_data, indent=2)}"}
            ]
        )
        report_md = response.choices[0].message.content
    else:
        print("[WARNING] DEEPSEEK_API_KEY not configured. Preserving existing audit report in outputs/")
        report_md = OUTPUT_FILE.read_text(encoding="utf-8") if OUTPUT_FILE.exists() else ""

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(report_md, encoding="utf-8")
    print(f"[SUCCESS] Audit report saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    generate_report()
