from flask import Flask, request, jsonify

app = Flask(__name__)

college_info = {
    "admission": """Admissions are open from June to August.
Required documents:
• 10th & 12th Marks Memo
• Transfer Certificate
• Aadhaar Card
• Passport Photos""",

    "courses": """Courses Offered:
• B.Tech
• MBA
• MCA
• BCA
• BBA
• M.Tech""",

    "fees": """Fee Structure:
B.Tech : ₹80,000/year
MBA     : ₹1,20,000/year
MCA     : ₹70,000/year
BCA     : ₹45,000/year""",

    "hostel": """Hostel Facilities:
• Separate hostels
• WiFi
• Food
• Laundry
• Security""",

    "placement": """Placement Details:
Highest Package : ₹18 LPA
Average Package : ₹5 LPA
Top Recruiters:
TCS
Infosys
Accenture
Wipro""",

    "library": """Library:
50,000+ Books
Digital Library
Reading Hall
E-Journals""",

    "contact": """Contact:
Phone: 9876543210
Email: info@college.edu"""
}


@app.route("/")
def home():
    return "College Information Assistant Backend Running"


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()

    if not data:
        return jsonify({"response": "No data received."})

    message = data.get("message", "").lower()

    for key in college_info:
        if key in message:
            return jsonify({"response": college_info[key]})

    return jsonify({
        "response":
        """I can answer questions about:

Admission
Courses
Fees
Hostel
Placement
Library
Contact"""
    })


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)

