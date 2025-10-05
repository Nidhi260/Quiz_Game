from quiz_data import quiz_data
from quiz_brain import QuizBrain
from ui import QuizInterface

quiz = QuizBrain(quiz_data)
quiz_ui = QuizInterface(quiz)
