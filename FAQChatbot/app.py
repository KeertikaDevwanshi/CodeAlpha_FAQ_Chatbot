from flask import Flask, render_template, request, jsonify

app = Flask(__name__)


faqs = {

    # College / CSE
    "cse timings": "For CSE students, college timings are generally from 8:30 AM to 6:00 PM.",
    "cse weekly off": "For CSE students, the weekly off is generally on Sunday and Monday.",
    "what is cse": "CSE stands for Computer Science and Engineering. It focuses on programming, computers, software, algorithms, databases, AI and other areas of computing.",

    # Programming
    "programming language": "CSE students can start with C++, Python or Java. C++ is especially useful for learning DSA.",
    "best programming language": "There is no single best language. C++, Python and Java are all useful. Choose one and build strong fundamentals.",
    "how to learn coding": "Start with programming basics, practice small problems regularly, then learn DSA and build projects.",
    "coding important": "Yes. Coding is an important skill for CSE students because it improves programming and problem-solving abilities.",

    # DSA
    "what is dsa": "DSA stands for Data Structures and Algorithms. It helps you organize data and solve problems efficiently.",
    "why learn dsa": "DSA improves problem-solving skills and is commonly used in coding interviews and software development.",
    "how to learn dsa": "Start with arrays, strings, searching, sorting, linked lists, stacks, queues, trees and graphs. Practice problems regularly.",
    "coding practice": "You can practice coding problems on platforms such as LeetCode, HackerRank and CodeChef.",

    # Development
    "what is web development": "Web development is the process of creating websites and web applications using technologies such as HTML, CSS and JavaScript.",
    "frontend": "Frontend development focuses on the part of a website that users see and interact with. HTML, CSS and JavaScript are the basics.",
    "backend": "Backend development handles the server, application logic, databases and APIs.",
    "full stack": "Full-stack development involves both frontend and backend development.",
    "what is flask": "Flask is a lightweight Python web framework used to build web applications and APIs.",

    # AI / ML
    "what is ai": "AI stands for Artificial Intelligence. It focuses on creating systems that can perform tasks that normally require human intelligence.",
    "what is machine learning": "Machine Learning is a branch of AI where computers learn patterns from data to make predictions or decisions.",
    "ai important": "AI is an important and growing field in computer science. Learning Python, mathematics and machine learning fundamentals can help you get started.",
    "how to learn ai": "Start with Python, basic mathematics, data handling and machine learning concepts. Then build small AI projects.",
    "ai projects": "CSE students can build projects such as chatbots, recommendation systems, image classifiers, translators and prediction systems.",

    # Databases
    "what is database": "A database is a system used to store, organize and manage data.",
    "what is sql": "SQL stands for Structured Query Language. It is used to store, retrieve and manage data in relational databases.",
    "why learn sql": "SQL is useful for working with databases and is an important skill for many software and data-related jobs.",

    # Projects / Hackathons
    "why build projects": "Projects help you apply what you learn, improve practical skills and create a portfolio for internships and jobs.",
    "what project should i build": "Start with a simple project based on your interests, such as a website, chatbot, AI tool or automation project.",
    "what is hackathon": "A hackathon is an event where participants work together to build a solution or project within a limited time.",
    "hackathon for beginners": "Yes. Beginners can participate in hackathons. Start with a simple idea and learn while building it.",

    # Career
    "cse career": "CSE offers career options such as software developer, web developer, data analyst, AI/ML engineer, cybersecurity professional and more.",
    "software developer": "A software developer designs, builds, tests and maintains software applications.",
    "internship": "Internships provide practical experience and help you understand how software development works in real-world environments.",
    "placement preparation": "For placements, focus on programming, DSA, CS fundamentals, projects, communication skills and interview practice."

}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/ask", methods=["POST"])
def ask():

    data = request.get_json()
    message = data["message"].lower()

    for question, answer in faqs.items():
        words = question.split()

        if all(word in message for word in words):
            return jsonify({"answer": answer})

    return jsonify({
        "answer": "Sorry, I don't know the answer to that yet. Please try another CSE-related question."
    })
    


if __name__ == "__main__":
    app.run(debug=True)