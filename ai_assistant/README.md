# Portfolio AI assistant

The assistant keeps approved public profile chunks and their Gemini embeddings in
PostgreSQL with pgvector. The API embeds each incoming question, retrieves only
active public chunks, and asks Gemini to answer from the retrieved context.

## Configuration

Set these environment variables in local `.env` and in the deployed backend:

- `GEMINI_API_KEY`: private server-side API key
- `GEMINI_MODEL`: generation model (default: `gemini-3.5-flash-lite`)
- `GEMINI_EMBEDDING_MODEL`: embedding model (default: `gemini-embedding-001`)
- `GEMINI_EMBEDDING_DIMENSIONS`: vector size (default: `384`)
- `GEMINI_TIMEOUT_SECONDS`: provider request timeout (default: `60`)
- `RAG_MIN_SIMILARITY`: retrieval score gate (default: `0.72`)

Gemini is called from Django. The model API key must not be sent to the React
client or committed to Git.

## Database and indexing

Enable pgvector once in the target PostgreSQL database:

```sql
CREATE EXTENSION IF NOT EXISTS vector;
```

Apply migrations, then index the curated public profile:

```bash
python manage.py migrate ai_assistant
python manage.py index_public_profile
```

Re-run the indexing command after changing the embedding provider/model or the
curated profile. Stored vectors must come from the same embedding model as
question vectors.

## Chat endpoint

`POST /api/v1/assistant/chat/`

```json
{
  "question": "What backend API work has Ankit done?"
}
```

Responses contain an `answer` and source references. If retrieval does not pass
the similarity threshold, the endpoint returns the public-information fallback
without calling Gemini for answer generation.
