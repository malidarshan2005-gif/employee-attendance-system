from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'employee-attendance-secret'
attendance_records = []


@app.route('/')
def home():
    return render_template('index.html')

@app.route('/checkin', methods=['POST'])
def checkin():
    employee_name = request.form.get('employee_name')
    checkin_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    for record in attendance_records:
        if record["employee_name"] == employee_name and record["checkout_time"] is None:
            flash(f'{employee_name} is already Checked In!', 'error')
            return redirect(url_for('home'))



    record = {
        "employee_name": employee_name,
        "checkin_time": checkin_time,
        "checkout_time": None
    }

    attendance_records.append(record)

    flash(f'{employee_name} Checked In Successfully!', 'success')
    return redirect(url_for('home'))
        
@app.route('/checkout', methods=['POST'])
def checkout():
    employee_name = request.form.get('employee_name')
    checkout_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    for record in attendance_records:
        if record["employee_name"] == employee_name and record["checkout_time"] is None:
            record["checkout_time"] = checkout_time
            
            checkin_datetime = datetime.strptime(record["checkin_time"], "%Y-%m-%d %H:%M:%S")

            checkout_datetime = datetime.now()

            working_duration = checkout_datetime - checkin_datetime

            record["working_duration"] = str(working_duration)

            flash(f'{employee_name} Checked Out Successfully!', 'success')
            return redirect(url_for('home'))
            
    flash(f'No active Check In record found for {employee_name}', 'error')
    return redirect(url_for('home'))    

@app.route('/attendance')
def attendance():
    total_records = len(attendance_records)

    search_name = request.args.get('search', '')

    filtered_records = [
        record for record in attendance_records
        if search_name.lower() in record["employee_name"].lower()
    ]

    active_employees = sum(1 for record in attendance_records if record["checkout_time"] is None)

    return render_template(
        'attendance.html',
        records=filtered_records,
        total_records=total_records,
        active_employees=active_employees
        )

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=True)
