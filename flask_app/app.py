from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

students_data = {
    "Abdul-Aziz": 77, "Abdullo": 47, "Abubakr": 59,
    "Ahmadjon": 69, "Amir": 44, "Behruz": 69,
    "Habibulloh": 51, "Ilyos": 64, "Maftunbek": 39,
    "Maryam": 28, "Mubarro": 22, "Najmiya": 60,
    "Otabek": 48, "Shahrom": 83, "Habibullo": 63,
    "Rukhshona": 31, "Osiya": 69, "Bakhtiyor": 32,
    "Muhammadjon": 0, "Timur": 89, "Gulsum": 36,
    "Rayhona": 39, "Abduvozit": 12, "Ismoiljon": 0,
    "Nizar": 72,
}

@app.route("/")
def home():
    return render_template("home.html", name="Muhammad Nizar Faris")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/students")
def students_page():
    search = request.args.get("search", "").title()
    sorted_students = dict(sorted(students_data.items(), key=lambda x: x[1], reverse=True))
    
    ranked_students = {}
    for idx, (n, s) in enumerate(sorted_students.items(), start=1):
        ranked_students[n] = {"score": s, "rank": idx}
    
    if search:
        filtered = {n: ranked_students[n] for n in ranked_students if search in n.title()}
    else:
        filtered = ranked_students

    return render_template("students.html", students=filtered, search=search)

@app.route("/student/<name>")
def student_page(name):
    name = name.title()
    if name in students_data:
        score = students_data[name]
        if score >= 80:
            result = "Excellent"
        elif score >= 50:
            result = "Good"
        elif score >= 1:
            result = "Needs improvement"
        else:
            result = "No data"
        return render_template("student.html", name=name, score=score, result=result)
    else:
        return render_template("not_found.html", name=name), 404

@app.route("/api/students")
def api_students():
    return jsonify(students_data)

@app.route("/api/student/<name>")
def api_student(name):
    if name in students_data:
        score = students_data[name]
        if score >= 80:
            result = "Excellent"
        elif score >= 50:
            result = "Good"
        elif score >= 1:
            result = "Needs improvement"
        else:
            result = "No data"
        return jsonify({"name": name, "score": score, "status": result})
    else:
        return jsonify({"error": "Student not found"}), 404

@app.route("/add", methods=["GET", "POST"])
def add_student():
    error = None
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        try:
            score = int(request.form.get("score", 0))
        except ValueError:
            score = -1

        if not name:
            error = "Name cannot be empty."
        elif name in students_data:
            error = "Student already exists."
        elif score < 0 or score > 100:
            error = "Score must be between 0 and 100."
        else:
            students_data[name] = score
            sorted_students = dict(sorted(students_data.items(), key=lambda x: x[1], reverse=True))
            return render_template("students.html", students=sorted_students, search="")

    return render_template("add.html", error=error)

if __name__ == "__main__":
    app.run(debug=True)