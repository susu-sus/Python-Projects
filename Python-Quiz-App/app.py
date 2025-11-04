from flask import Flask, render_template, request, redirect, url_for, session, flash
from questions import questions  # Make sure this file contains your list of questions

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Change this for production use


@app.route('/')
def home():
    """Home page with start button"""
    return render_template('home.html')


@app.route('/start_quiz')
def start_quiz():
    """Start the quiz: reset session and redirect to first question"""
    session.clear()
    session['current'] = 0
    session['answers'] = [None] * len(questions)
    return redirect(url_for('quiz'))


@app.route('/quiz', methods=['GET', 'POST'])
def quiz():
    """Display quiz questions and handle navigation"""
    if 'current' not in session:
        return redirect(url_for('home'))

    current = session['current']
    total = len(questions)
    question = questions[current]

    if request.method == 'POST':
        answer = request.form.get('answer')
        action = request.form.get('action')

        # Require answer before moving next or submitting
        if action in ['next', 'submit'] and not answer:
            flash("Please select an answer before proceeding!")
            return redirect(url_for('quiz'))

        # Save selected answer
        if answer:
            session['answers'][current] = answer

        # Navigation handling
        if action == 'next' and current < total - 1:
            session['current'] += 1
        elif action == 'previous' and current > 0:
            session['current'] -= 1
        elif action == 'submit':
            return redirect(url_for('result'))

        return redirect(url_for('quiz'))

    # Get previously selected answer for current question
    selected_answer = session['answers'][current]

    return render_template(
        'quiz.html',
        question=question,
        q_no=current + 1,
        total=total,
        selected_answer=selected_answer
    )


@app.route('/result')
def result():
    """Show result summary with total correct answers"""
    user_answers = session.get('answers', [])
    total = len(questions)
    correct = sum(1 for i, q in enumerate(questions) if user_answers[i] == q['answer'])
    return render_template('result.html', total=total, correct=correct)


@app.route('/summary')
def summary():
    """Show each question with user's answer and correct answer"""
    user_answers = session.get('answers', [])
    all_questions = []

    for i, q in enumerate(questions):
        all_questions.append({
            'no': i + 1,
            'question': q['question'],
            'user': user_answers[i],
            'correct': q['answer']
        })

    return render_template('summary.html', all_questions=all_questions)


@app.route('/restart')
def restart():
    """Restart the quiz and go back to home"""
    session.clear()
    return redirect(url_for('home'))


if __name__ == '__main__':
    app.run(debug=True)
