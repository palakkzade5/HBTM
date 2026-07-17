import random


class QuizAgent:

    def __init__(self):

        self.current_quiz = []

        self.question_bank = {

            "Java": [

                {
                    "question": "Which keyword is used to create an object in Java?",
                    "options": ["new", "this", "super", "class"],
                    "answer": "new"
                },

                {
                    "question": "Which loop executes at least once?",
                    "options": ["for", "while", "do while", "foreach"],
                    "answer": "do while"
                },

                {
                    "question": "Java is a ____ language.",
                    "options": [
                        "Object Oriented",
                        "Procedural",
                        "Assembly",
                        "Machine"
                    ],
                    "answer": "Object Oriented"
                },

                {
                    "question": "Which method is the entry point of a Java program?",
                    "options": [
                        "main()",
                        "start()",
                        "run()",
                        "execute()"
                    ],
                    "answer": "main()"
                },

                {
                    "question": "Which package is imported automatically?",
                    "options": [
                        "java.lang",
                        "java.util",
                        "java.io",
                        "java.sql"
                    ],
                    "answer": "java.lang"
                },

                {
                    "question": "Which keyword is used for inheritance?",
                    "options": [
                        "extends",
                        "implements",
                        "inherits",
                        "super"
                    ],
                    "answer": "extends"
                }

            ],

            "SQL": [

                {
                    "question": "Which SQL statement retrieves data?",
                    "options": [
                        "SELECT",
                        "INSERT",
                        "DELETE",
                        "UPDATE"
                    ],
                    "answer": "SELECT"
                },

                {
                    "question": "Which clause filters rows?",
                    "options": [
                        "WHERE",
                        "GROUP BY",
                        "ORDER BY",
                        "HAVING"
                    ],
                    "answer": "WHERE"
                },

                {
                    "question": "Which JOIN returns matching rows only?",
                    "options": [
                        "INNER JOIN",
                        "LEFT JOIN",
                        "RIGHT JOIN",
                        "FULL JOIN"
                    ],
                    "answer": "INNER JOIN"
                },

                {
                    "question": "COUNT() is an ______ function.",
                    "options": [
                        "Aggregate",
                        "Scalar",
                        "Date",
                        "String"
                    ],
                    "answer": "Aggregate"
                },

                {
                    "question": "Primary Key can contain NULL values.",
                    "options": [
                        "True",
                        "False"
                    ],
                    "answer": "False"
                }

            ],

            "Spring Boot": [

                {
                    "question": "Spring Boot is built on top of?",
                    "options": [
                        "Spring Framework",
                        "Hibernate",
                        "Servlet",
                        "JPA"
                    ],
                    "answer": "Spring Framework"
                },

                {
                    "question": "@RestController is used to create?",
                    "options": [
                        "REST APIs",
                        "Database",
                        "Frontend",
                        "Security"
                    ],
                    "answer": "REST APIs"
                },

                {
                    "question": "Which file stores Spring configuration?",
                    "options": [
                        "application.properties",
                        "config.java",
                        "pom.xml",
                        "index.html"
                    ],
                    "answer": "application.properties"
                },

                {
                    "question": "Spring Boot default embedded server is?",
                    "options": [
                        "Tomcat",
                        "Glassfish",
                        "JBoss",
                        "Jetty"
                    ],
                    "answer": "Tomcat"
                }

            ]

        }

    def generate_quiz(self, data):

        topic = data.topic.strip()

        if topic not in self.question_bank:

            return {

                "topic": topic,
                "message": "No quiz available.",
                "questions": []

            }

        questions = self.question_bank[topic][:]

        random.shuffle(questions)

        selected = questions[:data.num_questions]

        quiz = []

        for index, q in enumerate(selected, start=1):

            options = q["options"][:]
            random.shuffle(options)

            quiz.append({

                "id": index,
                "question": q["question"],
                "options": options,
                "answer": q["answer"]

            })

        # Store quiz internally for Evaluation Agent
        self.current_quiz = quiz

        # Return questions WITHOUT answers
        return {

            "topic": topic,

            "difficulty": data.difficulty,

            "total_questions": len(quiz),

            "questions": [

                {
                    "id": q["id"],
                    "question": q["question"],
                    "options": q["options"]
                }

                for q in quiz

            ]

        }


quiz_agent = QuizAgent()