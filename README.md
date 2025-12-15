# ai-agent-basics
![Static Badge](https://img.shields.io/badge/status-done-brightgreen?style=for-the-badge)
![Static Badge](https://img.shields.io/badge/type-learning_project-blue?style=for-the-badge)

Collection of small CrewAI/AutoGen-powered agent demos for content creation, job search automation, news curation, and research experiments, organized as runnable, focused subprojects.

## How to Start

### Environment
- Python 3.13+
- uv (fast Python package manager)
- git

### Quick Start

```bash
# Clone the repository
git clone https://github.com/davidKMJ/ai-agent-basics.git
cd ai-agent-basics

# Choose a subproject and install dependencies (example: content pipeline)
cd content-pipeline-agent
uv sync

# Run the chosen agent/flow
uv run python main.py

# For notebooks (AutoGen / first agent)
# cd ../deep-research-clone && uv sync && uv run jupyter notebook
# cd ../my-first-agent && uv sync && uv run jupyter notebook
```

Set required API keys in your environment (e.g., `FIRECRAWL_API_KEY` for content/job flows, `SERPER_API_KEY` and Playwright dependencies for the news reader) before running agents.

## Key Features
1. **Content pipeline** – Research a topic, draft blog/tweet/LinkedIn posts, and iterate with SEO/virality scoring until passing thresholds.
2. **Job hunter crew** – Search and rank roles against a resume knowledge base, rewrite the resume, and produce company research plus interview briefs.
3. **News reader crew** – Hunt, scrape, and summarize articles with curated final reports using search + Playwright scraping.
4. **Shared tools** – Firecrawl web search/scrape utilities and Serper search helpers usable across agents.
5. **Notebook labs** – AutoGen deep-research clone and first-agent notebook for experimenting with function calling and multi-agent patterns.

## Technical Stack
- **Python 3.13+** – core runtime for all agents
- **uv** – fast Python package manager and virtualenv management
- **PyProject** – modern Python project configuration (PEP 621)
- **Jupyter** – interactive notebook environment for experimentation
- **OpenAI SDK** – LLM API integration for first agent and function calling
- **CrewAI** – multi-agent orchestration framework with flows, crews, agents, tasks, and knowledge sources
- **AutoGen** – alternative multi-agent framework for collaborative agent teams
- **Pydantic** – typed data models and structured outputs for agent responses
- **Firecrawl** – web scraping and search API for content extraction
- **Serper** – Google search API integration via crewai-tools
- **Playwright** – browser automation for dynamic web scraping
- **BeautifulSoup** – HTML parsing and content extraction
- **python-dotenv** – environment variable management for API keys

## Project Structure
```
ai-agent-basics/
├── content-pipeline-agent/        # Flow-based content generator with SEO/virality scoring
│   ├── main.py                    # ContentPipelineFlow orchestration and entry point
│   ├── tools.py                   # Firecrawl-powered web_search_tool
│   ├── seo_crew.py                # SEO scoring crew
│   ├── virality_crew.py           # Virality scoring crew
│   └── pyproject.toml             # Python 3.13 + CrewAI + Firecrawl dependencies
├── job-hunter-agent/              # Multi-agent crew for job search and interview prep
│   ├── main.py                    # JobHunterCrew assembly and kickoff
│   ├── config/                    # Agent and task YAML configurations
│   ├── knowledge/resume.txt       # Resume knowledge source used by agents
│   ├── output/                    # Generated company research, interview prep, rewritten resume
│   ├── tools.py                   # Firecrawl-backed web_search_tool
│   └── pyproject.toml             # Python 3.13 + CrewAI + Firecrawl dependencies
├── news-reader-agent/             # News aggregation and summarization crew
│   ├── main.py                    # NewsReaderCrew assembly and kickoff
│   ├── tools.py                   # Serper search + Playwright scraping helpers
│   ├── output/                    # Harvested content summaries and final reports
│   └── pyproject.toml             # Python 3.13 + CrewAI + Playwright dependencies
├── deep-research-clone/           # Notebook experiments for research-style agents (AutoGen)
│   ├── deep-research-team.ipynb   # Multi-agent research workflow demo
│   ├── email_oprimizer_team.ipynb # Email optimizer experiment
│   └── pyproject.toml             # Project-specific dependencies and uv.lock
├── my-first-agent/                # Intro notebook for building a first agent
│   ├── main.ipynb                 # Walkthrough notebook
│   └── pyproject.toml             # Minimal dependencies
└── README.md                      # Project documentation
```

