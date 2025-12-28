from agents.web_agent import analyze_webpage
from agents.ppt_agent import generate_ppt

def run_agentic_flow(url: str):
    slides = analyze_webpage(url)
    generate_ppt(slides)