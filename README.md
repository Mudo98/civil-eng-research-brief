# Civil Engineering Research Brief Workflow

An automated Python pipeline that solves civil engineering research tasks by chaining three steps together—feeding the output of each stage directly into the next:

1. **Research (`research_topic`):** Queries the English Wikipedia API for technical articles on a given civil engineering problem.
2. **AI Summarization (`summarize_findings`):** Passes the raw research extracts to Gemini (`gemini-3.5-flash-lite`) to isolate failure mechanisms, geotechnical risks, and stabilization methods.
3. **Executive Formatting (`format_brief`):** Converts the AI summary into a structured, stakeholder-ready engineering brief saved to `engineering_brief.md`.

## Default Civil Engineering Use Case
By default, the workflow analyzes **expansive clay soil stabilization for foundations and road pavements** (addressing moisture-induced swelling, shrinkage, and differential settlement), while also allowing users to enter any custom civil engineering topic at runtime.

## Setup & Usage

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd civil-eng-research-brief
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure your API key:**
   Create a `.env` file in the project root:
   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

4. **Run the workflow:**
   ```bash
   python research_brief.py
   ```
