# TechMart AI Customer Support

A full-stack multi-agent AI customer support portal for TechMart Electronics. Customers log in and chat with an AI system that detects intent and routes queries to one of five specialized agents (Billing, Technical, Product, Complaint, FAQ), each using Retrieval-Augmented Generation (RAG) from a company knowledge base.

## Run & Operate

- **Frontend:** `pnpm --filter @workspace/support-app run dev` (port auto-assigned, proxied at `/`)
- **Backend:** `bash backend/start.sh` (port 8000, proxied at `/api`)
- **Re-ingest knowledge base:** `cd backend && python -m rag.ingest --force`
- **Required secrets:** `OPENAI_API_KEY` (set in Replit Secrets), `SESSION_SECRET` (auto-set)

## Stack

- **Frontend:** React 18 + Vite + Tailwind CSS + wouter routing + framer-motion
- **Backend:** Python FastAPI + Uvicorn
- **Auth:** JWT via python-jose, bcrypt via passlib (email/password)
- **Database:** SQLite via SQLAlchemy (users + conversation history)
- **LLM:** OpenAI GPT-4o-mini (configurable in `backend/llm/client.py`)
- **Embeddings:** all-MiniLM-L6-v2 via ChromaDB's DefaultEmbeddingFunction (onnxruntime)
- **Vector DB:** ChromaDB (persistent, stored in `backend/vectorstore/chroma_db/`)

## Where things live

```
backend/
├── main.py                    FastAPI app entry point
├── start.sh                   Startup script (ingest + uvicorn)
├── requirements.txt           Python dependencies
├── api/                       Route handlers (auth, chat, history, deps)
├── agents/                    Intent detector + router + 5 specialized agents
├── llm/                       OpenAI client wrapper + system prompts (tune here)
├── rag/                       Loader, chunker, retriever, ingest pipeline
├── embeddings/                ChromaDB DefaultEmbeddingFunction wrapper
├── models/                    SQLAlchemy models (User, Conversation) + Pydantic schemas
├── database/                  DB engine, session factory, CRUD helpers
├── vectorstore/chroma_db/     Persistent ChromaDB data
└── data/support.db            SQLite database

artifacts/support-app/src/
├── pages/Login.tsx            Login + register page (JWT stored in localStorage)
├── pages/Chat.tsx             Main protected chat interface
├── components/MessageBubble.tsx  Message rendering + agent badges + RAG sources
├── components/AgentBadge.tsx  Colored pill per agent type
├── components/TypingIndicator.tsx Animated dots while awaiting response
├── hooks/useChat.ts           State management: messages, sendMessage, loadHistory
└── services/api.ts            All fetch calls + token helpers (getToken, setAuth, clearAuth)

knowledge_base/                5 TechMart Electronics markdown docs (RAG source of truth)
├── FAQ.md
├── RefundPolicy.md
├── ShippingPolicy.md
├── Warranty.md
└── Pricing.md
```

## Architecture decisions

- **Python backend replaces the Node api-server:** The managed `artifacts/api-server` workflow now runs `bash backend/start.sh` (Python FastAPI on port 8000) instead of the original Node/Express server. The artifact.toml was updated to route `/api` → port 8000.
- **ChromaDB DefaultEmbeddingFunction instead of sentence-transformers:** Uses all-MiniLM-L6-v2 via onnxruntime (lighter, no torch dependency, avoids uv resolution conflicts on NixOS).
- **One ChromaDB collection for all agents:** All knowledge base chunks share one collection. The router retrieves from the pool and passes context to all matched agents — agents decide relevance from their system prompts.
- **Multi-intent routing:** If a query spans multiple intents (e.g. billing + complaint), both agents run and their responses are combined with labeled sections.
- **JWT in localStorage:** Simple 30-day tokens. Keys: `tm_token` (JWT), `tm_user` (JSON user object).
- **SQLite (not PostgreSQL):** User explicitly requested SQLite for simplicity, with plans to migrate later.

## Tuning agents

Each agent's behaviour is controlled entirely by its system prompt in `backend/llm/prompts.py`. The 6 prompts are clearly separated constants:
- `INTENT_DETECTION_PROMPT`
- `BILLING_AGENT_PROMPT`
- `TECHNICAL_AGENT_PROMPT`
- `PRODUCT_AGENT_PROMPT`
- `COMPLAINT_AGENT_PROMPT`
- `FAQ_AGENT_PROMPT`

## User preferences

- Python FastAPI backend (not Node)
- SQLite for now (migrate to MongoDB/Postgres later)
- JWT auth (email/password, not Replit Auth or Clerk)
- Keep agent prompts clearly separated for individual tuning
- Log which agent(s) handled each query in responses

## Gotchas

- The `artifacts/api-server` workflow now runs the Python backend (not Node). The Node api-server source in `artifacts/api-server/src/` is unused.
- Python packages are installed via Replit's package manager (`uv`). Do NOT use `pip install` manually — packages go into `.pythonlibs/`.
- After updating `knowledge_base/` docs, run `cd backend && python -m rag.ingest --force` to re-embed.
- `sentence-transformers` cannot be installed via uv on NixOS (torch conflict) — use ChromaDB's DefaultEmbeddingFunction instead.
- The backend reads `SESSION_SECRET` from env for JWT signing. In dev it falls back to a hardcoded dev secret. Set a real secret in Replit Secrets for production.

## Pointers

- See `pnpm-workspace` skill for monorepo structure
- Agent prompts: `backend/llm/prompts.py`
- RAG retrieval: `backend/rag/retriever.py`
- Intent detection: `backend/agents/intent_detector.py`
- Agent routing: `backend/agents/router.py`
