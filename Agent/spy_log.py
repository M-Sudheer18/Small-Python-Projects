import os
import re
import time
import pickle
import zipfile
import threading
from threading import Lock, Semaphore, Thread

INTELLIGENCE_VAULT = []
vault_lock = Lock() # Lock for Synchronization
agent_semaphore = Semaphore(3)         # Three Agents at a Time

SECRET_FOLDER = "secret_files"
OUTPUT_FOLDER = "extracted_report"
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# Regex
EMAIL_PATTERN = r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+"
DATE_PATTERN  = r"\b\d{2}-\d{2}-\d{4}\b"
CODE_PATTERN  = r"\b[A-Z]{2}-\d{2}-[A-Z]+\b"
KEYWORD_PATTERN = r"\b(TOP-SECRET|URGENT|CONFIDENTIAL)\b"

# File Processing Function
def analyze_file(filename, agent_name):
    with agent_semaphore:  # Semaphore Controls Concurrency
        print(f"[{agent_name}] Started Analyzing {filename}")
        time.sleep(2)

        file_path = os.path.join(SECRET_FOLDER, filename)
        # File Handling
        with open(file_path, 'r') as file:
            content = file.read()

        # Random Access
        with open(file_path, "r") as file:
            file.seek(0)
            first_20_chars = file.read(20)

        # Regex Extraction
        extracted_data = {
            "agent": agent_name,
            "file": filename,
            "emails": re.findall(EMAIL_PATTERN, content),
            "dates": re.findall(DATE_PATTERN, content),
            "codes": re.findall(CODE_PATTERN, content),
            "keywords": re.findall(KEYWORD_PATTERN, content),
            "preview": first_20_chars
        }

        # Thread Synchronization (LOCK)
        with vault_lock:
            INTELLIGENCE_VAULT.append(extracted_data)

        # Save the Reports 
        report_file = os.path.join(OUTPUT_FOLDER, f"report_{filename}")
        with open(report_file, "w") as report:
            for key, value in extracted_data.items():
                report.write(f"{key}: {value}")

        print(f"[{agent_name}] Finished {filename}")


def main():
    print("\n HGA Mission Started")
    threads = []

    for idx, file in enumerate(os.listdir(SECRET_FOLDER)):
        agent_name = f"Agent-{idx+1}"
        t = Thread(
            target=analyze_file,
            args=(file, agent_name)
        )
        threads.append(t)
        t.start()

    # Thread Join
    for t in threads:
        t.join()

    print("\n Saving Intelligence using Pickle")

    # Pickle Data
    with open("intel.pkl", "wb") as pkl_file:
        pickle.dump(INTELLIGENCE_VAULT, pkl_file)

    print("Zipping the mission Report..")
    with zipfile.ZipFile("mission_report.zip", "w") as zipf:
        zipf.write("intel.pkl")
        for file in os.listdir(OUTPUT_FOLDER):
            zipf.write(os.path.join(OUTPUT_FOLDER, file))

    print("\n Mission Completed Successfully")

# Entry Point
if __name__ == "__main__":
    main()