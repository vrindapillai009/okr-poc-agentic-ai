from agents.orchestrator import run_agentic_flow

if __name__ == "__main__":
    url = "https://www.scrum.org/resources/what-is-scrum"
    run_agentic_flow(url)
    print("PPT created successfully.")