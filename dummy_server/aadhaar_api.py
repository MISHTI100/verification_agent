from flask import Flask, request, jsonify

app = Flask(__name__)

# Dummy Aadhaar database (for demo)
AADHAAR_DB = {
    "111122223333": {
        "name": "Suhana",
        "dob": "2003-05-12",
        "status": "ACTIVE"
    },
    "999988887777": {
        "name": "Test User",
        "dob": "1999-01-01",
        "status": "INACTIVE"
    }
}

@app.route("/verify-aadhaar", methods=["POST"])
def verify_aadhaar():
    data = request.json
    aadhaar = data.get("aadhaar")
    dob = data.get("dob")

    record = AADHAAR_DB.get(aadhaar)

    if record and record["dob"] == dob and record["status"] == "ACTIVE":
        return jsonify({
            "verified": True,
            "name": record["name"]
        })

    return jsonify({
        "verified": False,
        "reason": "Invalid Aadhaar or DOB"
    }), 400


if __name__ == "__main__":
    app.run(port=5001)
