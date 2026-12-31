import os
import requests
from dotenv import load_dotenv
from google import genai

# Load GEMINI_API_KEY from .env file
load_dotenv()

client = genai.Client()
MODEL_ID = "gemini-3.5-flash-lite"

def research_topic(topic: str) -> str:
    """Step 1: Fetch raw technical information on the civil engineering topic."""
    print(f"\n[1/3] Researching topic: '{topic}'...")

    url = "https://en." + "wikipedia.org/w/api.php"
    headers = {"User-Agent": "CivilEngResearchBot/1.0 (educational project)"}

    # Try exact topic first, then fall back to core keywords if needed
    queries = [topic, " ".join(topic.split()[:4])]
    search_results = []

    for query in queries:
        search_params = {
            "action": "query",
            "list": "search",
            "srsearch": query,
            "format": "json",
            "srlimit": 3,
        }
        search_res = requests.get(url, params=search_params, headers=headers, timeout=10)
        search_res.raise_for_status()
        search_results = search_res.json().get("query", {}).get("search", [])
        if search_results:
            break

    if not search_results:
        raise ValueError(f"No research articles found for topic: {topic}")

    titles = "|".join(item["title"] for item in search_results)

    # Fetch plain-text summaries for those articles
    extract_params = {
        "action": "query",
        "prop": "extracts",
        "exintro": True,
        "explaintext": True,
        "titles": titles,
        "format": "json",
    }
    extract_res = requests.get(url, params=extract_params, headers=headers, timeout=10)
    extract_res.raise_for_status()
    pages = extract_res.json().get("query", {}).get("pages", {})

    raw_sections = []
    for page in pages.values():
        title = page.get("title", "Untitled")
        extract = page.get("extract", "").strip()
        if extract:
            raw_sections.append(f"Source: {title}\n{extract}")

    raw_research = "\n\n---\n\n".join(raw_sections)
    print(f"      Collected {len(raw_sections)} technical sources ({len(raw_research)} characters).")
    return raw_research

def summarize_findings(topic: str, raw_research: str) -> str:
    """Step 2: Summarize the raw research findings using Gemini."""
    print("[2/3] Summarizing raw findings with AI...")

    prompt = (
        f"You are a senior civil engineer. Analyze the raw research notes below on "
        f"'{topic}' and extract the key engineering insights.\n\n"
        f"Provide concise bullet points covering:\n"
        f"- Core technical problem & failure mechanisms\n"
        f"- Key geotechnical/structural risk factors\n"
        f"- Proven engineering solutions & stabilization methods\n\n"
        f"RAW RESEARCH:\n{raw_research}"
    )

    response = client.models.generate_content(
        model=MODEL_ID,
        contents=prompt,
    )
    summary = response.text.strip()
    print("      Summary generated.")
    return summary

def format_brief(topic: str, summary: str) -> str:
    """Step 3: Format the summarized findings into a professional engineering brief."""
    print("[3/3] Formatting final professional brief...")

    prompt = (
        f"Convert the summarized engineering findings below into a polished, "
        f"executive-ready Technical Brief in Markdown format.\n\n"
        f"Include these exact sections:\n"
        f"# Engineering Technical Brief: {topic}\n"
        f"## 1. Executive Summary\n"
        f"## 2. Problem Statement & Failure Mechanisms\n"
        f"## 3. Recommended Engineering Solutions\n"
        f"## 4. Field Implementation & Quality Control Notes\n\n"
        f"Keep the tone authoritative, practical, and clear for project stakeholders.\n\n"
        f"SUMMARIZED FINDINGS:\n{summary}"
    )

    response = client.models.generate_content(
        model=MODEL_ID,
        contents=prompt,
    )
    brief = response.text.strip()
    print("      Brief formatted successfully.")
    return brief

def main():
    default_topic = "Expansive clay soil stabilization for foundations and road pavements"
    user_input = input(
        f"Enter a civil engineering topic (or press Enter for default):\n> "
    ).strip()
    topic = user_input if user_input else default_topic

    # Chained workflow: output of each step feeds directly into the next
    raw_research = research_topic(topic)
    ai_summary = summarize_findings(topic, raw_research)
    professional_brief = format_brief(topic, ai_summary)

    output_file = "engineering_brief.md"
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(professional_brief)

    print("\n" + "=" * 60)
    print(professional_brief)
    print("=" * 60)
    print(f"\nSaved final brief to '{output_file}'.")

if __name__ == "__main__":
    main()
