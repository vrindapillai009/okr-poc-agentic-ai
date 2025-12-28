import os
import json
from dotenv import load_dotenv
from openai import OpenAI
from tools.web_scraper import scrape_webpage

load_dotenv()

DATA_DIR = "Data"
os.makedirs(DATA_DIR, exist_ok=True)

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def analyze_webpage(url: str) -> list:
    # 1. Scrape webpage
    raw_content = scrape_webpage(url)

    # 2. Persist raw content (agent input evidence)
    raw_path = os.path.join(DATA_DIR, "raw_web_content.txt")
    with open(raw_path, "w", encoding="utf-8") as f:
        f.write(raw_content)

    # 3. Prompt
    prompt = f"""
    You are an AI agent that converts webpage content into
    a PowerPoint slide plan.

    Instructions:
    - Create 6–10 slides
    - Each slide must have a clear title
    - Content should be concise bullet-style text
    - Return ONLY valid JSON
    - Output must start with '[' and end with ']'
    - Do NOT include backticks
    - Do NOT include markdown
    - Do NOT include explanations


    JSON format:
    [
      {{
        "title": "Slide title",
        "content": "Bullet point text"
      }}
    ]

    Webpage content:
    {raw_content}
    """

    # 4. LLM call
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3
    )

    llm_output = response.choices[0].message.content.strip()
    if llm_output.startswith("```"):
      llm_output = llm_output.strip("`")
      llm_output = llm_output.replace("json", "", 1).strip()
    # 5. Parse JSON safely
    try:
        slides = json.loads(llm_output)
    except json.JSONDecodeError as e:
        with open(os.path.join(DATA_DIR, "llm_raw_output.txt"), "w", encoding="utf-8") as f:
            f.write(llm_output)
        raise ValueError(
            "LLM did not return valid JSON. Raw output saved to Data/llm_raw_output.txt"
        ) from e

    # 6. Persist structured agent output
    slides_path = os.path.join(DATA_DIR, "llm_slide_plan.json")
    with open(slides_path, "w", encoding="utf-8") as f:
        json.dump(slides, f, indent=2)

    return slides
