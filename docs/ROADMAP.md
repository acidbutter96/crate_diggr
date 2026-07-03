# Development Roadmap

## Roadmap

### Phase 1 — Local graph with fake data

Goal:

> Prove the LangGraph workflow works.

Tasks:

* create shared state
* create graph
* create fake Spotify tools
* create recommendation agent
* create evaluator agent
* add tests

---

### Phase 2 — FastAPI API

Goal:

> Expose the workflow through HTTP.

Tasks:

* add `/health`
* add `/recommend`
* add request/response schemas
* return recommendations and evaluation

---

### Phase 3 — MCP integration

Goal:

> Replace fake Spotify data with Spotify MCP calls.

Tasks:

* create MCP client wrapper
* implement Spotify MCP tools
* handle tool failures
* add retries and timeouts

---

### Phase 4 — Observability

Goal:

> Track what happens inside the workflow.

Tasks:

* structured logs
* latency per node
* tool call tracking
* fallback tracking
* error tracking

---

### Phase 5 — Evals

Goal:

> Measure recommendation quality.

Tasks:

* create golden dataset
* run regression evals
* calculate recommendation relevance
* calculate playlist coherence
* track fallback rate

---

### Phase 6 — Production-ready architecture

Goal:

> Prepare for deployment.

Tasks:

* Docker
* PostgreSQL or SQLite persistence
* Redis cache
* AWS Lambda/SQS or ECS later
* Terraform later

---

## Local Development

### Install dependencies

```bash
poetry install
```

### Run API

```bash
poetry run uvicorn crate_diggr.main:app --reload
```

### Run tests

```bash
poetry run pytest
```

### Run evals

```bash
poetry run crate-diggr-evals
```

---

## Example API Request

```bash
curl -X POST http://localhost:8000/recommend \
  -H "Content-Type: application/json" \
  -d '{
    "request": "Create a dark synth playlist based on my recent tracks",
    "approved_for_write_actions": false
  }'
```

---

## Example Response

```json
{
  "user_request": "Create a dark synth playlist based on my recent tracks",
  "listening_history": [
    {
      "name": "Blue Monday",
      "artist": "New Order"
    }
  ],
  "recommended_tracks": [
    {
      "name": "A Forest",
      "artist": "The Cure",
      "reason": "Dark atmosphere and strong bassline."
    }
  ],
  "playlist_plan": {
    "name": "Crate Diggr Recommendations",
    "tracks": []
  },
  "evaluation": {
    "recommendation_count": 10,
    "playlist_ready": true,
    "human_approval_required": true
  }
}
```

---

## Interview Talking Points

This project is useful for interview discussion because it shows:

* MCP integration with Spotify
* multi-agent architecture
* LangGraph shared state
* tool calling
* human-in-the-loop design
* observability
* evals
* cost optimization
* production AI thinking

Main interview phrase:

> Crate Diggr is a multi-agent music discovery assistant connected to Spotify through MCP. It analyzes listening history, explains music context, recommends similar tracks, and prepares playlists with human approval. The focus is not only the LLM response, but the engineering around the workflow: tools, shared state, observability, evals, fallback, and cost control.

---

## License

MIT License.
