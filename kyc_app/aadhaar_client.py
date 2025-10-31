import requests
from api_keys import AADHAAR_API_KEY

def verify_aadhaar_number(aadhaar_number):
    if not aadhaar_number.isdigit() or len(aadhaar_number) != 12:
        return False
    # Fake verification logic (for demo)
    # Replace with actual provider API
    return aadhaar_number[-1] in "02468"  # even last digit => valid
