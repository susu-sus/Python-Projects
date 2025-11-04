Mini Project 1: Python Quiz Web Application
===============================================================================================

Description
------------------------------------------------------------------------

A simple web-based quiz app built with Python and Flask.
Users can answer multiple-choice questions, navigate between them, and view their score along with correct answers at the end.

Requirements
------------------------------------------------------------------------

Python 3.x installed

Flask installed (pip install flask)

VS Code (or any code editor)

Web browser (Chrome)


Setup Instructions in VS Code
-------------------------------------------------------------------------

Open VS Code and open the project folder.

Open a terminal in VS Code (Ctrl + ~).

Install Flask using : pip install flask


Run the Flask application:
-------------------------------------------------------------------------

python app.py


Open your browser and go to:
-------------------------------------------------------------------------

http://127.0.0.1:5000/


Start the quiz and use the Next / Previous buttons.
Click Submit on the last question to view your results.

Project Structure
--------------------------------------------------------------------------
python-quiz/
│
├─ app.py                  # Flask application
├─ questions.py            # Quiz questions
├─ templates/
│   ├─ quiz.html           # Quiz page
│   └─ result.html         # Result page
├─ static/
│   └─ style.css           # CSS styles
└─ README.txt              # Setup instructions