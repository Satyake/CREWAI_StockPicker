# StockPicker Crew

StockPicker Crew is a CrewAI project that scans current news for trending companies in a sector, researches each candidate, and selects the strongest investment idea. The crew runs as a hierarchical workflow with a manager agent coordinating three specialized agents.

## What It Does

The crew runs in three stages:

1. A news analyst finds 2-3 trending public companies in a target sector.
2. A financial researcher builds a deeper report on each company.
3. A stock picker selects the best company, writes the final decision, and sends a notification through Mailjet.

Current default input:

```python
inputs = {"sector": "AI"}
```

This is defined in [`main.py`](e:\CREWAI\stockpicker\src\stockpicker\main.py).

## Architecture

Agents:

- `trending_company_finder`: finds trending companies from recent news using `SerperDevTool`
- `financial_researcher`: analyzes each shortlisted company
- `stock_picker`: selects the final company and sends a notification
- `manager`: coordinates the crew in hierarchical mode

Tasks:

- `find_trending_companies`
- `research_trending_companies`
- `pick_best_company`

Main implementation:

- [`crew.py`](e:\CREWAI\stockpicker\src\stockpicker\crew.py)
- [`agents.yaml`](e:\CREWAI\stockpicker\src\stockpicker\config\agents.yaml)
- [`tasks.yaml`](e:\CREWAI\stockpicker\src\stockpicker\config\tasks.yaml)
- [`push_tool.py`](e:\CREWAI\stockpicker\src\stockpicker\tools\push_tool.py)

## Requirements

- Python `>=3.10,<3.14`
- `uv`
- CrewAI-compatible model access
- Serper API key for news search
- Mailjet credentials for notifications

Install `uv` if needed:

```bash
pip install uv
```

## Setup

From the project root:

```bash
crewai installl
```

## Environment Variables

Add these values to [`.env`](e:\CREWAI\stockpicker\.env):

```env
MODEL=gpt-4o-mini
OPENAI_API_KEY=your_openai_api_key
SERPER_API_KEY=your_serper_api_key
MAILJET_API_KEY=your_mailjet_api_key
MAILJET_SECRET=your_mailjet_secret
```

Notes:

- `MODEL` controls the model string used by the agents in config.
- `SERPER_API_KEY` is required because `trending_company_finder` uses `SerperDevTool`.
- `MAILJET_API_KEY` and `MAILJET_SECRET` are required by the email notification tool.

## Run

From the project root:

```bash
crewai run
```

If `uv` cache permissions fail on Windows, run:

```powershell
$env:UV_CACHE_DIR="E:\CREWAI\stockpicker\.uv-cache"
crewai run
```

## Outputs

The crew writes artifacts to the `output` directory:

- `output/trending_companies.json`
- `output/research_report.json`
- `output/decision.md`

## Project Structure

```text
stockpicker/
├── src/stockpicker/
│   ├── config/
│   │   ├── agents.yaml
│   │   └── tasks.yaml
│   ├── tools/
│   │   └── push_tool.py
│   ├── crew.py
│   └── main.py
├── output/
├── .env
├── pyproject.toml
└── README.md
```

## Development Notes

- The crew uses `Process.hierarchical` with an explicit `manager_agent`.
- Task `agent` names in `tasks.yaml` must match the corresponding `@agent` method names in [`crew.py`](e:\CREWAI\stockpicker\src\stockpicker\crew.py).
- `output_pydantic` expects model classes, not model instances.

## Support

- CrewAI docs: https://docs.crewai.com
- CrewAI GitHub: https://github.com/joaomdmoura/crewai
