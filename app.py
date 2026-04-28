from flask import Flask, render_template, request, redirect
from db import get_db
from datetime import date

app = Flask(__name__)

# ---------------- Dashboard ----------------
@app.route('/')
def dashboard():
    conn = get_db()
    cur = conn.cursor(dictionary=True)

    cur.execute("SELECT * FROM employee_tasks ORDER BY task_date DESC")
    tasks = cur.fetchall()

    cur.execute("SELECT SUM(hours_spent) as total FROM employee_tasks WHERE task_date = CURDATE()")
    hours = cur.fetchone()

    conn.close()

    return render_template("dashboard.html", tasks=tasks, hours=hours)


# ---------------- Add Task ----------------
@app.route('/add', methods=['GET', 'POST'])
def add_task():
    if request.method == 'POST':
        name = request.form['employee_name']
        title = request.form['task_title']
        desc = request.form['task_description']
        hours = request.form['hours_spent']
        status = request.form['status']

        conn = get_db()
        cur = conn.cursor()

        cur.execute(
            """INSERT INTO employee_tasks
            (employee_name, task_title, task_description, hours_spent, status, task_date)
            VALUES (%s, %s, %s, %s, %s, %s)""",
            (name, title, desc, hours, status, date.today())
        )

        conn.commit()
        conn.close()

        return redirect('/')

    return render_template('add_task.html')


# ---------------- View Tasks ----------------
@app.route('/view')
def view_tasks():
    conn = get_db()
    cur = conn.cursor(dictionary=True)

    cur.execute("SELECT * FROM employee_tasks ORDER BY task_date DESC")
    tasks = cur.fetchall()

    conn.close()

    return render_template("view_tasks.html", tasks=tasks)


# ---------------- Run App ----------------
if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)
