"""Episode 07: list a bucket, download a file, upload a result."""
import os
from pathlib import Path

from dotenv import load_dotenv
from google.cloud import storage

load_dotenv()
client = storage.Client()
bucket = client.bucket(os.environ["COURSE_BUCKET"])

print("Files in the bucket:")
for blob in client.list_blobs(bucket, max_results=20):
    print(f"  {blob.name}  ({blob.size} bytes)")

# Upload a small result file
result = Path("result.txt")
result.write_text("Hello from the course\n", encoding="utf-8")
bucket.blob("course/result.txt").upload_from_filename(result)
print("Uploaded course/result.txt")

# Download it again
Path("downloads").mkdir(exist_ok=True)
bucket.blob("course/result.txt").download_to_filename("downloads/result.txt")
print("Downloaded to downloads/result.txt")
