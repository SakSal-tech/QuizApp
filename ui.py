THEME_COLOR = "#375362"
from tkinter import *
from quiz_brain import QuizBrain


class QuizInterface:
    # : means that the quizbrain is from the class QuizBrain
    def __init__(self, quiz_brain: QuizBrain):
        self.quiz = quiz_brain
        self.window = Tk()
        self.window.title("Quizzer")
        self.window.config(padx=20, pady=20, background=THEME_COLOR)  # padding 20 all 4 sides
        self.score_label = Label(text="Score: 0", fg="white",
                                 background=THEME_COLOR)  # set background ths same as window because the label has white backround
        self.score_label.grid(row=0, column=1)
        #self.Qno_label = Label(text=f"Question Number: 0", fg="white",
        #background=THEME_COLOR)  # set background ths same as window because the label has white backround
        # self.Qno_label.grid(row=0, column=0)

        self.canvas = Canvas(height=150, width=300, background="white", highlightcolor="red",
                             highlightbackground="yellow")
        # make the text fit in the box to set the width smaller than overall text
        self.text = self.canvas.create_text(150, 50, text="placeholder", width=260, font=("Arial", 12, "italic"))
        self.canvas.grid(row=1, column=0, columnspan=2,
                         pady=50)  # put the canvas on windows. start from column 0 and span in 2 columns
        # put padding between the text and images and at the top
        right = PhotoImage(file="images/true.png")
        self.true_button = Button(image=right, highlightthickness=0, command=self.true_pressed)
        self.true_button.grid(row=2, column=1)
        wrong = PhotoImage(file="images/false.png")
        self.false_button = Button(image=wrong, highlightthickness=0, command=self.false_pressed)
        self.false_button.grid(row=2, column=0)

        self.get_next_question()
        self.window.mainloop()  # endless loop, checks if update needs

    def get_next_question(self):
        if self.quiz.still_has_questions():

            self.score_label.config(text=f"Score: {self.quiz.score}")
            #self.Qno_label.config(text=f"Question Number: {self.quiz.question_number}")
            # call the next question from to get output
            q_text = self.quiz.next_question()
            # update the text
            self.canvas.itemconfig(self.text, text=q_text)
        elif not self.quiz.still_has_questions():
            self.canvas.config(bg="white")
            self.canvas.itemconfig(self.text, text="You reached the end of the quiz.")
            # self.canvas.config(background="white")
            # self.true_button.config(state="disabled")
            # self.false_button.config(state="disabled")
            self.window.after(10000, self.Restart())

    def Restart(self):
        self.canvas.itemconfig(self.text,text=" Press tick for yes or x for no?")
        if self.true_button:
            self.quiz.question_number = 0
            self.quiz.score = 0
            # call the next question from to get output
            q_text = self.quiz.next_question()
            # update the text
            self.canvas.itemconfig(self.text, text=q_text)
        elif self.false_button:
            self.canvas.itemconfig(self.text, text="You have chosen to end the quiz. Good bye")
            self.true_button.config(state="disabled")
            self.false_button.config(state="disabled")
            #exit()


    def true_pressed(self):
        #answer = input("please click X True or  tick for False")
        self.Feedback(self.quiz.check_answer("True"))

    def false_pressed(self):
        isright = self.quiz.check_answer("False")
        self.Feedback(isright)

    def Feedback(self, isright):
        if isright:  # it will return True or False depending on what it gets back from True_pressed and False pressed
            # where this function is called.
            self.canvas.config(bg="green")
        else:
            self.canvas.config(bg="red")
        # delay 1 second. You can add brackets because this is an input
        self.window.after(1000, self.get_next_question)
