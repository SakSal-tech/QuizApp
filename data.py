import requests

parameters = {
    "amount": 10,
    #"category": "Science: Computers",
    "type": "boolean"
}
response = requests.get(url="https://opentdb.com/api.php", params=parameters)
response.raise_for_status()#raises HTTP error
data = response.json() # .json returns jason contents otherwise returns exception
question_data = data["results"]

# question_data = [
#   {
#     "type": "boolean",
#     "difficulty": "medium",
#     "category": "Science: Computers",
#     "question": "FLAC stands for &quot;Free Lossless Audio Condenser&quot;&#039;",
#     "correct_answer": "False",
#     "incorrect_answers": [
#       "True"
#     ]
#   },
#   {
#     "type": "boolean",
#     "difficulty": "medium",
#     "category": "Science: Computers",
#     "question": "Android versions are named in alphabetical order.",
#     "correct_answer": "True",
#     "incorrect_answers": [
#       "False"
#     ]
#   },
#   {
#     "type": "boolean",
#     "difficulty": "easy",
#     "category": "Science: Computers",
#     "question": "In most programming languages, the operator ++ is equivalent to the statement &quot;+= 1&quot;.",
#     "correct_answer": "True",
#     "incorrect_answers": [
#       "False"
#     ]
#   },
#   {
#     "type": "boolean",
#     "difficulty": "medium",
#     "category": "Science: Computers",
#     "question": "Early RAM was directly seated onto the motherboard and could not be easily removed.",
#     "correct_answer": "True",
#     "incorrect_answers": [
#       "False"
#     ]
#   },
#   {
#     "type": "boolean",
#     "difficulty": "medium",
#     "category": "Science: Computers",
#     "question": "All program codes have to be compiled into an executable file in order to be run. This file can then be executed on any machine.",
#     "correct_answer": "False",
#     "incorrect_answers": [
#       "True"
#     ]
#   },
#   {
#     "type": "boolean",
#     "difficulty": "easy",
#     "category": "Science: Computers",
#     "question": "Linux was first created as an alternative to Windows XP.",
#     "correct_answer": "False",
#     "incorrect_answers": [
#       "True"
#     ]
#   },
#   {
#     "type": "boolean",
#     "difficulty": "medium",
#     "category": "Science: Computers",
#     "question": "The common software-programming acronym &quot;I18N&quot; comes from the term &quot;Interlocalization&quot;.",
#     "correct_answer": "False",
#     "incorrect_answers": [
#       "True"
#     ]
#   },
#   {
#     "type": "boolean",
#     "difficulty": "easy",
#     "category": "Science: Computers",
#     "question": "Time on Computers is measured via the EPOX System.",
#     "correct_answer": "False",
#     "incorrect_answers": [
#       "True"
#     ]
#   },
#   {
#     "type": "boolean",
#     "difficulty": "easy",
#     "category": "Science: Computers",
#     "question": "The programming language &quot;Python&quot; is based off a modified version of &quot;JavaScript&quot;.",
#     "correct_answer": "False",
#     "incorrect_answers": [
#       "True"
#     ]
#   },
#   {
#     "type": "boolean",
#     "difficulty": "medium",
#     "category": "Science: Computers",
#     "question": "It&#039;s not possible to format a write-protected DVD-R Hard Disk.",
#     "correct_answer": "True",
#     "incorrect_answers": [
#       "False"
#     ]
#   }
# ]