import html


class QuizBrain:

    question_number: int

    def __init__(self, q_list):
        self.question_number = 0
        self.score = 0
        self.question_list = q_list
        self.current_question = None

    def still_has_questions(self):
        return self.question_number < len(self.question_list)

    def next_question(self):
        while self.question_number <= len(self.question_list):
            # find the current question
            self.current_question = self.question_list[self.question_number]
            self.question_number += 1
            # question text is from question model.py class Question. In the main a new object of this class is created
            q_text = html.unescape(
                self.current_question.text)  # unescape html entities such as & and  https://www.w3schools.com/html/html_entities.asp
            return f"Q.{self.question_number}: {q_text}"
            # This is commented out because we are not using the text based q & a
            #user_answer = input(f"Q.{self.question_number}: {q_text} (True/False): ")
            #self.check_answer(user_answer)

    def check_answer(self, user_answer):
        correct_answer = self.current_question.answer
        if user_answer.lower() == correct_answer.lower():
            self.score += 1
            return True
            #print("You got it right!")
        else:
            #print("That's wrong.")
            return False

        #print(f"Your current score is: {self.score}/{self.question_number}")
        #print("\n")
