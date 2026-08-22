import os
import shutil
from huggingface_hub import snapshot_download

MAX_FILES = 250  # adjust down for a leaner corpus, up to 723 for everything

def fetch_schemes():
    print("Downloading myScheme dataset (this may take a few minutes)...")
    local_path = snapshot_download(repo_id="shrijayan/gov_myscheme", repo_type="dataset")

    dest = "data/schemes"
    os.makedirs(dest, exist_ok=True)

    count = 0
    for root, dirs, files in os.walk(local_path):
        for file in files:
            if file.lower().endswith(".pdf"):
                if count >= MAX_FILES:
                    break
                shutil.copy(os.path.join(root, file), os.path.join(dest, file))
                count += 1
        if count >= MAX_FILES:
            break

    print(f"Copied {count} scheme PDFs to {dest}")

if __name__ == "__main__":
    fetch_schemes()