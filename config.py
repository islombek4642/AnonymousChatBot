import os

# Read from environment variables on Railway (or local .env if you use one)
BOT_TOKEN = os.getenv("BOT_TOKEN", "")
_admin_id = os.getenv("ADMIN_ID", "")

# Ensure ADMIN_ID is an int when provided; fallback to 0 if not set
try:
    ADMIN_ID = int(_admin_id) if _admin_id != "" else 0
except ValueError:
    ADMIN_ID = 0

if not BOT_TOKEN:
    # Optional: warn in logs if token is missing. The app will raise later when trying to start.
    import logging
    logging.warning("BOT_TOKEN environment variable is not set. Set it in Railway > Variables.")
