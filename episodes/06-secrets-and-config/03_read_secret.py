"""Episode 06: read a secret from Secret Manager. Access is checked by IAM (episode 05).

Change SECRET_ID below, then run it (as a script or in a notebook cell).
Never print a real secret: this prints only its length.
"""
import os

from dotenv import load_dotenv
from google.cloud import secretmanager

SECRET_ID = "demo-secret"   # <- the name of the secret in Secret Manager

load_dotenv()
name = f"projects/{os.environ['GOOGLE_CLOUD_PROJECT']}/secrets/{SECRET_ID}/versions/latest"

client = secretmanager.SecretManagerServiceClient()
value = client.access_secret_version(name=name).payload.data.decode("utf-8")
print(f"Secret {SECRET_ID} read, {len(value)} characters.")
