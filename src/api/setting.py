# src/api/setting.py
# Configuration settings for the API
import os
from dotenv import load_dotenv

# Load environment variables from .env file if it exists
load_dotenv()


# Enabled for Debug Logging
DEBUG = os.environ.get("DEBUG", "false").lower() != "false"

# API Route Prefix
API_ROUTE_PREFIX = os.environ.get("API_ROUTE_PREFIX", "/api/v1")

# Application Metadata
TITLE = "T.U.L.I.P - The Universal LLM Inference Proxy"
SUMMARY = "OpenAI-Compatible RESTful APIs for Any LLM"
VERSION = "0.1.0"
DESCRIPTION = """
Use OpenAI-Compatible RESTful APIs for Any LLM.
"""

# API Key Prefix
API_KEY_PREFIX = "tulip-"

# Default Model Preferences (default fallback model)
DEFAULT_MODEL = os.environ.get("DEFAULT_MODEL", "anthropic.claude-3-sonnet-20240229-v1:0")
DEFAULT_EMBEDDING_MODEL = os.environ.get("DEFAULT_EMBEDDING_MODEL", "cohere.embed-multilingual-v3")
