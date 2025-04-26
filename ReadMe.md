# Quiz App – Computer Science Revision Tool

An educational quiz application built in Python to support secondary-level computer science revision. The app presents multiple-choice questions through a graphical interface and provides instant feedback and scoring.

## Overview

This project was created as a teaching and revision tool for computer science students but could be modified for any subject. It focuses on reinforcing core concepts through interactive quizzes while also serving as a practical example of structuring a small Python application using object-oriented principles.

Questions are dynamically retrieved from an external API, allowing the quiz content to change between sessions and remain engaging for students.

## Technologies Used

- **Python** – Core application logic
- **Tkinter** – Graphical user interface (GUI)
- **Open Trivia DB API** – Dynamic quiz question generation
- **Object-Oriented Programming (OOP)** – Modular design and maintainability
- **HTTP Requests** – External API integration

## Features

- Interactive quiz interface built with Tkinter
- Dynamically generated questions from an external trivia API
- Real-time scoring and progress tracking
- Clear separation of data, logic, and user interface
- Designed for classroom use and independent revision

## Project Structure

├── data.py # Retrieves question data from the API

├── question_model.py # Defines the Question data model

├── quiz_brain.py # Handles quiz logic, scoring, and flow

├── ui.py # Tkinter-based user interface

├── main.py # Application entry point


## How It Works

1. The application fetches quiz questions from the Open Trivia DB API.
2. Each question is converted into a Question object.
3. The quiz engine controls question flow, answer validation, and scoring.
4. The Tkinter interface displays questions and captures user responses.
5. Feedback is given immediately after each answer.

## Skills thi project reinforces:

- Object-oriented design
- Event-driven programming
- Separation of concerns
- Practical API usage

It is suitable for demonstrating both **learning outcomes for students** and **software structure for developers**.

## Future Improvements

- Difficulty and topic selection
- Local question bank support
- Timed quizzes
- Result export for teachers
- Improved UI styling

## Intended Audience

- Secondary computer science students
- Educators looking for interactive revision tools
- Developers reviewing structured beginner-to-intermediate Python projects

## Future Improvements

- Difficulty and topic selection
- Local question bank support
- Timed quizzes
- Result export for teachers
- Improved UI styling

## Intended Audience

- Secondary computer science students
- Educators looking for interactive revision tools
- Developers reviewing structured beginner-to-intermediate Python projects

