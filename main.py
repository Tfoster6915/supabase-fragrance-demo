import os
from typing import Any
from dotenv import load_dotenv
from supabase import create_client, Client


def get_env(name: str) -> str:
    """Fetch an environment variable or raise an error if missing."""
    v = os.getenv(name)
    if not v:
        raise RuntimeError(f"Missing required environment variable: {name}")
    return v


def main() -> None:
    # Load .env file
    load_dotenv()

    # Get Supabase credentials from environment
    url = get_env("SUPABASE_URL")
    key = get_env("SUPABASE_ANON_KEY")
    table = os.getenv("SUPABASE_TABLE", "fragrance_reviews")  # fallback if not set

    # Connect to Supabase
    supabase: Client = create_client(url, key)

    # Run a simple query: select all columns, limit 5
    resp = (
        supabase.table(table)
        .select("*")
        .limit(5)
        .execute()
    )

    # Print results
    data: list[dict[str, Any]] = getattr(resp, "data", None) or []
    print(f"Fetched {len(data)} rows from '{table}':")
    for r in data:
        print(r)


if __name__ == "__main__":
    main()


