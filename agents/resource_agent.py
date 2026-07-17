class ResourceAgent:

    def __init__(self):

        self.resources = {

            "Java": {

                "videos": [
                    {
                        "title": "Java Full Course - Bro Code",
                        "url": "https://www.youtube.com/results?search_query=java+bro+code"
                    },
                    {
                        "title": "Java Placement Course - Apna College",
                        "url": "https://www.youtube.com/results?search_query=java+apna+college"
                    }
                ],

                "articles": [
                    {
                        "title": "Oracle Java Documentation",
                        "url": "https://docs.oracle.com/javase/tutorial/"
                    },
                    {
                        "title": "W3Schools Java",
                        "url": "https://www.w3schools.com/java/"
                    }
                ],

                "practice": [
                    {
                        "platform": "LeetCode",
                        "problem": "Palindrome Number"
                    },
                    {
                        "platform": "LeetCode",
                        "problem": "Two Sum"
                    },
                    {
                        "platform": "HackerRank",
                        "problem": "Java Loops"
                    }
                ],

                "mini_project": "Student Management System",

                "estimated_time": "3 Hours"

            },

            "Spring Boot": {

                "videos": [
                    {
                        "title": "Spring Boot Tutorial",
                        "url": "https://www.youtube.com/results?search_query=spring+boot+course"
                    }
                ],

                "articles": [
                    {
                        "title": "Spring Official Documentation",
                        "url": "https://spring.io/guides"
                    }
                ],

                "practice": [
                    {
                        "platform": "Build",
                        "problem": "REST API CRUD Application"
                    }
                ],

                "mini_project": "Employee Management API",

                "estimated_time": "4 Hours"

            },

            "SQL": {

                "videos": [
                    {
                        "title": "SQL Full Course",
                        "url": "https://www.youtube.com/results?search_query=sql+course"
                    }
                ],

                "articles": [
                    {
                        "title": "SQLBolt",
                        "url": "https://sqlbolt.com/"
                    }
                ],

                "practice": [
                    {
                        "platform": "LeetCode",
                        "problem": "Combine Two Tables"
                    },
                    {
                        "platform": "LeetCode",
                        "problem": "Second Highest Salary"
                    }
                ],

                "mini_project": "Library Database",

                "estimated_time": "2.5 Hours"

            }

        }

    def get_resources(self, data):

        topic = data.topic

        if topic in self.resources:

            return {

                "topic": topic,

                "skill_level": data.skill_level,

                "learning_style": data.learning_style,

                **self.resources[topic]

            }

        return {

            "topic": topic,

            "message": "Resources not available yet.",

            "videos": [],

            "articles": [],

            "practice": [],

            "mini_project": "",

            "estimated_time": "0 Hours"

        }


resource_agent = ResourceAgent()