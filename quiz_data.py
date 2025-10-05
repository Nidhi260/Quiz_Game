import random

quiz_data = [
    {"question": "What is the capital of France?", "options": ["Paris", "Berlin", "Rome", "Madrid"], "answer": "Paris"},
    {"question": "Which language is used for web apps?", "options": ["Python", "HTML", "C++", "Java"], "answer": "HTML"},
    {"question": "What is 2 + 5 * 3?", "options": ["17", "21", "15", "19"], "answer": "17"},
    {"question": "Who developed Python?", "options": ["Guido van Rossum", "Elon Musk", "Dennis Ritchie", "Mark Zuckerberg"], "answer": "Guido van Rossum"},
    {"question": "Which year was Python created?", "options": ["1989", "1991", "2000", "2010"], "answer": "1991"},
]

random.shuffle(quiz_data)
