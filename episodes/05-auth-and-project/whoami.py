"""Episode 05: who am I, which project, which region? No keys in the code.

Application Default Credentials (ADC) find the identity: in Workbench it is the machine's
service account (or your user); on a laptop it is `gcloud auth application-default login`.
"""
import os

import google.auth
from dotenv import load_dotenv

load_dotenv()

credentials, project = google.auth.default()
print("Project from ADC:  ", project)
print("Identity:          ", getattr(credentials, "service_account_email", "user login"))
print("Project from .env: ", os.environ.get("GOOGLE_CLOUD_PROJECT", "(not set)"))
print("Region from .env:  ", os.environ.get("GOOGLE_CLOUD_LOCATION", "(not set)"))
