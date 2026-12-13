"""Episode 06: read a secret from Secret Manager. Access is checked by IAM (episode 05).

Usage: python read_secret.py my-secret-name
Never print a real secret: this prints only its length.
"""
import os
import sys

from dotenv import load_dotenv
from google.cloud import secretmanager

load_dotenv()
secret_id = sys.argv[1] if len(sys.argv) > 1 else "demo-secret"
name = f"projects/{os.environ['GOOGLE_CLOUD_PROJECT']}/secrets/{secret_id}/versions/latest"

client = secretmanager.SecretManagerServiceClient()
value = client.access_secret_version(name=name).payload.data.decode("utf-8")
print(f"Secret {secret_id} read, {len(value)} characters.")
