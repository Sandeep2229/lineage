# Lineage

Why did the orders service move off Postgres while billing stayed? Lineage traces a decision through incident reports, architecture records and implementation notes in the Nimbus sample dataset.

## Explore the evidence

Start with the [decision records](decisions.json), inspect the [graph for ADR-007](graph/adr_007.json), then compare the [saved evaluation](eval_results_small.json) with the [questions and scoring rules](eval.py). These files can be read offline.

## How it works

1. [Build the graph](build_graph.py) from the curated relationships between documents.
2. [Ingest the corpus](ingest.py) into HydraDB with document metadata.
3. [Query the FastAPI service](app.py) to retrieve passages, follow graph paths and check a proposed change against recorded decisions.
4. Run the same questions with graph retrieval enabled and disabled. The evaluator checks expected terms, so a passing answer still needs a human check for factual accuracy.

## Run the demo

Use a Python environment with the HydraDB SDK that exports `hydra_db.HydraDB` and `hydra_db.helpers.build_string`. Bring your own SDK installation and HydraDB credentials. Set `HYDRA_DB_API_KEY` and either `OPENAI_API_KEY` or `ANTHROPIC_API_KEY` in a local `.env`. Set `LLM_MODEL` to a model available to that provider. Use a dedicated `LINEAGE_DB` for the sample data.

```sh
python -m pip install fastapi uvicorn httpx python-dotenv pydantic
python -c 'from hydra_db import HydraDB; from hydra_db.helpers import build_string'
python build_graph.py
python ingest.py
python -m uvicorn app:app
```

Ingest once per fresh dataset. Open http://127.0.0.1:8000/ and try the question above. Run `python eval.py` separately to write `eval_results.json`. Both interactive queries and evaluation can incur provider costs.

[Browse the Python API](API_MAP.md)

## Architecture at a glance

```mermaid
flowchart TD
    A["Retrieve decision evidence"] --> B["Optionally expand graph paths"] --> C["Generate an answer with sources"]
```
