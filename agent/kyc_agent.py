# kyc_agent.py
from agentic import Agent, Tool
import requests

# -----------------------------
# Tool: Verify Aadhar
# -----------------------------
def verify_aadhar(aadhar_number, dob):
    """
    Calls the dummy server to verify Aadhar number and DOB.
    Returns the JSON response from the server.
    """
    url = "http://127.0.0.1:5001/verify-aadhaar"
    payload = {"aadhar": aadhar_number, "dob": dob}
    try:
        response = requests.post(url, json=payload)
        return response.json()
    except Exception as e:
        return {"status": "FAILED", "reason": str(e)}

# Wrap as an Agentic Tool
aadhar_tool = Tool(
    name="Verify Aadhar",
    func=verify_aadhar,
    description="Verify user's Aadhar number and DOB using dummy API."
)

# -----------------------------
# KYC Agent Definition
# -----------------------------
kyc_agent = Agent(
    name="KYC Verification Agent",
    description="This agent verifies user KYC details like Aadhar and DOB.",
    tools=[aadhar_tool]
)

# -----------------------------
# Run the Agent
# -----------------------------
if __name__ == "__main__":
    print("=== KYC Verification Agent ===")
    aadhar_number = input("Enter Aadhar Number: ")
    dob = input("Enter DOB (YYYY-MM-DD): ")

    # Agent calls the tool to verify
    result = kyc_agent.run("Verify Aadhar", aadhar_number, dob)

    # Display result
    if result.get("verified"):
        print(f"✅ Verification Successful for Aadhar {aadhar_number}")
    else:
        print(f"❌ Verification Failed: {result.get('reason', 'Unknown error')}")
