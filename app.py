from flask import Flask, request, render_template_string
import random

app = Flask(__name__)

# Automatic AI Question Generator
def generate_questions(topic):

    questions = []

    for i in range(10):

        if topic.lower() == "python":

            num = random.randint(1, 4)

            if num == 1:
                question = {
                    "question": "Which keyword is used to create a function in Python?",
                    "options": ["def", "func", "class", "method"],
                    "answer": "def"
                }

            elif num == 2:
                question = {
                    "question": "Which symbol is used for comments in Python?",
                    "options": ["#", "//", "--", "/*"],
                    "answer": "#"
                }

            elif num == 3:
                question = {
                    "question": "Which data type stores True or False values?",
                    "options": ["bool", "float", "string", "int"],
                    "answer": "bool"
                }

            else:
                question = {
                    "question": "Python is mainly used for?",
                    "options": [
                        "Software Development",
                        "Cooking",
                        "Painting",
                        "Driving"
                    ],
                    "answer": "Software Development"
                }

        elif topic.lower() == "ai":

            num = random.randint(1, 4)

            if num == 1:
                question = {
                    "question": "What does AI stand for?",
                    "options": [
                        "Artificial Intelligence",
                        "Automatic Input",
                        "Advanced Internet",
                        "Artificial Interface"
                    ],
                    "answer": "Artificial Intelligence"
                }

            elif num == 2:
                question = {
                    "question": "Machine Learning is a subset of?",
                    "options": [
                        "AI",
                        "Cyber Security",
                        "Networking",
                        "Cloud Computing"
                    ],
                    "answer": "AI"
                }

            elif num == 3:
                question = {
                    "question": "AI can recognize speech and images.",
                    "options": [
                        "True",
                        "False",
                        "Only Images",
                        "Only Audio"
                    ],
                    "answer": "True"
                }

            else:
                question = {
                    "question": "AI is used in?",
                    "options": [
                        "Chatbots",
                        "Cars",
                        "Healthcare",
                        "All of These"
                    ],
                    "answer": "All of These"
                }

        else:

            # Fully Automatic Random Questions
            num1 = random.randint(1, 50)
            num2 = random.randint(1, 50)

            correct = str(num1 + num2)

            options = [
                correct,
                str(num1),
                str(num2),
                str(num1 * num2)
            ]

            random.shuffle(options)

            question = {
                "question": f"What is {num1} + {num2} ?",
                "options": options,
                "answer": correct
            }

        questions.append(question)

    return questions

# HOME PAGE
@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        topic = request.form["topic"]

        questions = generate_questions(topic)

        html = """

        <!DOCTYPE html>

        <html>

        <head>

            <title>AI Quiz Generator</title>

            <style>

                body{
                    font-family:Arial;
                    background:#f0f2f5;
                    text-align:center;
                }

                .container{
                    width:70%;
                    margin:auto;
                    background:white;
                    padding:30px;
                    margin-top:30px;
                    border-radius:10px;
                }

                .question{
                    text-align:left;
                    margin-top:20px;
                    padding:15px;
                    background:#f9f9f9;
                    border-radius:5px;
                }

                button{
                    padding:12px 20px;
                    background:blue;
                    color:white;
                    border:none;
                    cursor:pointer;
                    margin-top:20px;
                }

                input[type=text]{
                    padding:10px;
                    width:60%;
                }

            </style>

        </head>

        <body>

            <div class="container">

                <h1>AI Based Quiz Generator</h1>

                <form action="/submit" method="POST">

                {% for q in questions %}

                    <div class="question">

                        <h3>{{ loop.index }}. {{ q.question }}</h3>

                        {% for option in q.options %}

                            <input
                                type="radio"
                                name="q{{ loop.index }}"
                                value="{{ option }}"
                                required
                            >

                            {{ option }}

                            <br><br>

                        {% endfor %}

                        <input
                            type="hidden"
                            name="correct{{ loop.index }}"
                            value="{{ q.answer }}"
                        >

                    </div>

                {% endfor %}

                <button type="submit">
                    Submit Quiz
                </button>

                </form>

            </div>

        </body>

        </html>

        """

        return render_template_string(
            html,
            questions=questions
        )

    return """

    <!DOCTYPE html>

    <html>

    <head>

        <title>AI Quiz Generator</title>

        <style>

            body{
                font-family:Arial;
                background:#f0f2f5;
                text-align:center;
            }

            .container{
                width:50%;
                margin:auto;
                background:white;
                padding:40px;
                margin-top:100px;
                border-radius:10px;
            }

            input{
                padding:12px;
                width:70%;
            }

            button{
                padding:12px 20px;
                background:black;
                color:white;
                border:none;
                cursor:pointer;
                margin-top:20px;
            }

        </style>

    </head>

    <body>

        <div class="container">

            <h1>AI Based Quiz Generator</h1>

            <form method="POST">

                <input
                    type="text"
                    name="topic"
                    placeholder="Enter Topic (Python / AI / Math)"
                    required
                >

                <br><br>

                <button type="submit">
                    Generate Quiz
                </button>

            </form>

        </div>

    </body>

    </html>

    """

# RESULT PAGE
@app.route("/submit", methods=["POST"])
def submit():

    score = 0
    total = 0

    for key in request.form:

        if key.startswith("q"):

            total += 1

            user_answer = request.form[key]

            correct_answer = request.form.get(
                "correct" + key[1:]
            )

            if user_answer == correct_answer:
                score += 1

    return f"""

    <!DOCTYPE html>

    <html>

    <head>

        <title>Quiz Result</title>

        <style>

            body{{
                font-family:Arial;
                background:#f0f2f5;
                text-align:center;
            }}

            .box{{
                width:50%;
                margin:auto;
                background:white;
                padding:40px;
                margin-top:100px;
                border-radius:10px;
            }}

            a{{
                text-decoration:none;
                background:blue;
                color:white;
                padding:10px 20px;
            }}

        </style>

    </head>

    <body>

        <div class="box">

            <h1>Your Score: {score}/{total}</h1>

            <br><br>

            <a href="/">
                Generate Another Quiz
            </a>

        </div>

    </body>

    </html>

    """

# RUN SERVER
if __name__ == "__main__":
    app.run(debug=True)