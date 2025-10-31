import pandas as pd
from pathlib import Path

CSV_PATH = Path(__file__).resolve().parent.parent / "data" / "kyc_records.csv"
CSV_PATH.parent.mkdir(exist_ok=True)

COLUMNS = ["username", "aadhaar_number", "aadhaar_verified", "document_text", "status"]

def read_records():
    if CSV_PATH.exists():
        return pd.read_csv(CSV_PATH)
    else:
        return pd.DataFrame(columns=COLUMNS)

def save_record(username, aadhaar_number, aadhaar_verified, document_text, status):
    df = read_records()
    # Update if username exists, else append
    df = df[df["username"] != username]
    new_row = {
        "username": username,
        "aadhaar_number": aadhaar_number,
        "aadhaar_verified": aadhaar_verified,
        "document_text": document_text,
        "status": status
    }
    df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
    df.to_csv(CSV_PATH, index=False)

def get_user_record(username):
    df = read_records()
    user_data = df[df["username"] == username]
    return user_data.to_dict(orient="records")
