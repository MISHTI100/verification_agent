import requests

def verify_aadhaar(aadhaar_number: str, dob: str) -> dict:
    """
    Tool: Calls Aadhaar verification API
    """
    url = "http://127.0.0.1:5001/verify-aadhaar"

    payload = {
        "aadhaar": aadhaar_number,
        "dob": dob
    }

    try:
        response = requests.post(url, json=payload, timeout=5)

        if response.status_code == 200:
            return response.json()

        return {
            "verified": False,
            "reason": "Verification failed"
        }

    except Exception as e:
        return {
            "verified": False,
            "reason": str(e)
        }
