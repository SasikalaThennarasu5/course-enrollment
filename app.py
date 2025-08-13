from flask import Flask, render_template, flash, redirect, url_for
from flask_wtf import FlaskForm
from wtforms import StringField, SelectField, IntegerField, SubmitField
from wtforms.validators import DataRequired, Email, NumberRange

app = Flask(__name__)
app.secret_key = "supersecretkey"  # Needed for CSRF + flash messages

class EnrollmentForm(FlaskForm):
    student_name = StringField("Student Name", validators=[DataRequired()])
    email = StringField("Email", validators=[DataRequired(), Email()])
    course = SelectField("Course", choices=[
        ('python', 'Python Development'),
        ('web', 'Web Development'),
        ('data', 'Data Science')
    ], validators=[DataRequired()])
    age = IntegerField("Age", validators=[DataRequired(), NumberRange(min=18, max=60, message="Age must be between 18 and 60")])
    submit = SubmitField("Enroll")

    @app.route("/")
    def home():
        return redirect(url_for("enroll"))

@app.route("/enroll", methods=["GET", "POST"])
def enroll():
    form = EnrollmentForm()
    if form.validate_on_submit():
        flash(f"Hi {form.student_name.data}, you enrolled in {form.course.data}!", "success")
        return redirect(url_for("enroll"))
    return render_template("enroll.html", form=form)

if __name__ == "__main__":
    app.run(debug=True)
