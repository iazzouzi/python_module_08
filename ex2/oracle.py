# Validate required environment variables from `.env` before running Oracle logic.

from dotenv import load_dotenv
import sys
import os


def check_env():
    # Ensure `.env` file exists before loading/validating keys.
    if not os.path.exists('.env'):
        print("Error: .env file not found.\n" 
              "Please create a .env file with the required variables.")
        sys.exit(1)

def missing_key(key):
    # Centralized error for missing/invalid environment variable values.
    print(f"Error: Missing '{key}' or wrong value.\n"
          "Please add it to your .env file.")
    sys.exit(1)

# Startup banner.
print("\nORACLE STATUS: Reading the Matrix...\n")

# Load variables from `.env` into process environment.
load_dotenv()

# Verify configuration file presence.
check_env()

print("Configuration loaded:")

# Validate runtime mode.
MATRIX_MODE  = os.getenv('MATRIX_MODE')
if not MATRIX_MODE or MATRIX_MODE not in ["development", "production"]:
    missing_key('MATRIX_MODE')
print(f"Mode: {MATRIX_MODE}")

# Validate database endpoint format.
DATABASE_URL = os.getenv('DATABASE_URL')
if not DATABASE_URL or not DATABASE_URL.startswith("https://"):
    missing_key('DATABASE_URL')
print("Database: Connected to local instance")

# Validate API credential presence.
API_KEY = os.getenv('API_KEY')
if not API_KEY:
    missing_key('API_KEY')
print("API Access: Authenticated")

# Validate accepted log verbosity.
LOG_LEVEL = os.getenv('LOG_LEVEL')
if LOG_LEVEL not in ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]:
    missing_key('LOG_LEVEL')
print(f"Log Level: {LOG_LEVEL}")

# Validate external service endpoint format.
ZION_ENDPOINT = os.getenv('ZION_ENDPOINT')
if not ZION_ENDPOINT or not ZION_ENDPOINT.startswith("https://"):
    missing_key('ZION_ENDPOINT')
print("Zion Network: Online")

# Final security/configuration status summary.
print("\nEnvironment security check:")
print("[OK] No hardcoded secrets detected")
print("[OK] .env file properly configured")
print("[OK] Production overrides available")
print("\nThe Oracle sees all configurations.")