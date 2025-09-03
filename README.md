# supabase-fragrance-demo

Tiny Python project (managed by **UV**) that connects to **Supabase** using environment variables.

## Run
uv sync
Copy-Item .env.example .env
notepad .env   # paste your real SUPABASE_URL and SUPABASE_ANON_KEY; set SUPABASE_TABLE
uv run python main.py
