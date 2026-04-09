from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Enhanced knowledge base
def get_bot_response(user_input):
    user_input = user_input.lower()

    # Admissions
    if "admission" in user_input:
        return "Admissions are open! You can apply online through our official portal. Eligibility depends on the course."
    
    # Courses / Curriculum
    elif "course" in user_input or "curriculum" in user_input:
        return "We offer B.Tech, BBA, MBA, BCA, MCA programs. Our curriculum is industry-oriented with practical projects, internships, and certifications."
    
    # Fees
    elif "fees" in user_input:
        return "Fees vary by course. Scholarships and installment options are available for eligible students."
    
    # Campus / Environment
    elif "campus" in user_input or "environment" in user_input:
        return "Our campus is green, eco-friendly, and equipped with modern classrooms, labs, libraries, sports facilities, and WiFi."
    
    # Placement
    elif "placement" in user_input:
        return "We have a dedicated placement cell. Top companies visit every year with good salary packages."
    
    # Hostel
    elif "hostel" in user_input:
        return "Separate hostels are available for boys and girls with 24/7 security, WiFi, and mess facilities."
    
    # Faculty
    elif "faculty" in user_input:
        return "Our faculty members are highly qualified and experienced with strong industry and academic backgrounds."
    
    # Contact
    elif "contact" in user_input:
        return "You can contact us at college@email.com or call +91-1234567890."
    
    else:
        return "I can help with admissions, courses, fees, campus, placements, hostel, and more. Please ask something specific 😊"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message")
    response = get_bot_response(user_message)
    return jsonify({"response": response})

if __name__ == "__main__":
    app.run(debug=True)