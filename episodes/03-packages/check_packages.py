"""Episode 03: check which packages are installed, and their versions.

Install everything for the course first (in the terminal):
    pip install -r requirements.txt
In a notebook use %pip install ... and then restart the kernel.
"""
from importlib.metadata import PackageNotFoundError, version

PACKAGES = ["pandas", "python-dotenv", "google-cloud-bigquery", "google-cloud-storage",
            "google-genai", "google-adk"]

for name in PACKAGES:
    try:
        print(f"{name:25} {version(name)}")
    except PackageNotFoundError:
        print(f"{name:25} NOT INSTALLED")
