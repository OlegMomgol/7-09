from flask import Flask, render_template, request

app = Flask(__name__)


SCHEDULE = {
    "Пн": ["09:00 - Математика", "11:00 - Физика", "13:00 - Программирование"],
    "Вт": ["10:00 - История", "12:00 - Английский язык"],
    "Ср": ["09:00 - Алгоритмы", "11:00 - Базы данных", "14:00 - Физкультура"],
    "Чт": ["10:00 - Экономика", "12:00 - Веб-разработка"],
    "Пт": ["09:00 - Философия", "11:00 - Проектная работа"]
}


@app.route("/", methods=["GET", "POST"])
def index():

    selected_day = "Пн"

    if request.method == "POST":
        selected_day = request.form.get("day", "Пн")

    lessons = SCHEDULE.get(selected_day, [])

    return render_template(
        "index.html",
        days=list(SCHEDULE.keys()),
        selected_day=selected_day,
        lessons=lessons
    )


if __name__ == "__main__":
    app.run(debug=True)