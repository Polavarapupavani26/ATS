from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# --------------------------
# 1️⃣ Home Page
# --------------------------
@app.route('/')
def home():
    return render_template('index.html')

# --------------------------
# 2️⃣ Login Page
# --------------------------
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        # You can add authentication logic here later
        return redirect(url_for('upload'))  # after login -> upload page
    return render_template('login.html')

# --------------------------
# 3️⃣ Signup Page
# --------------------------
@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        name = request.form['fullname']
        email = request.form['email']
        password = request.form['password']
        # You can store user info in a database here later
        return redirect(url_for('upload'))  # after signup -> upload page
    return render_template('signup.html')

# --------------------------
# 3️⃣ Upload Resume Page
# --------------------------
@app.route('/upload', methods=['GET', 'POST'])
def upload():
    if request.method == 'POST':
        job_role = request.form.get('job_role')
        job_description = request.form.get('job_description')
        resume_file = request.files.get('resume')
        # You can save resume file here if needed
        return redirect(url_for('evaluation'))  # after check match -> evaluation page
    return render_template('upload.html')

# --------------------------
# 4️⃣ Evaluation Page
# --------------------------
@app.route('/evaluation', methods=['GET', 'POST'])
def evaluation():
    if request.method == 'POST':
        fullname = request.form.get('fullname')
        experience = request.form.get('experience')
        university = request.form.get('university')
        test_score = int(request.form.get('test_score', 0))
        interview_score = int(request.form.get('interview_score', 0))

        # Basic scoring logic
        final_score = (test_score * 0.4) + (interview_score * 0.6)

        return render_template(
            'result.html',
            fullname=fullname,
            experience=experience,
            university=university,
            test_score=test_score,
            interview_score=interview_score,
            final_score=round(final_score, 2)
        )

    return render_template('evalution.html')

# --------------------------
# 5️⃣ Result Page
# --------------------------
@app.route('/generate_result', methods=['POST'])
def generate_result():
    fullname = request.form.get('fullname')
    experience = request.form.get('experience')
    university = request.form.get('university')
    test_score = int(request.form.get('test_score', 0))
    interview_score = int(request.form.get('interview_score', 0))

    final_score = (test_score * 0.4) + (interview_score * 0.6)

    return render_template(
        'result.html',
        fullname=fullname,
        experience=experience,
        university=university,
        test_score=test_score,
        interview_score=interview_score,
        final_score=round(final_score, 2)
    )

# --------------------------
# Run Flask App
# --------------------------
if __name__ == '__main__':
    app.run(debug=True)
