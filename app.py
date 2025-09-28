from flask import Flask, render_template, request, redirect, session
from database import init_db, signup_employee, login_employee, save_form_data, get_branch_data

from database import delete_entry  # make sure this is imported
from database import update_entry  # make sure this is imported



app = Flask(__name__)
app.secret_key = 'your_secret_key'
init_db()

@app.route('/')
def home():
    return redirect('/login')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    error = None
    if request.method == 'POST':
        emp_code = request.form['emp_code']
        branch_no = request.form['branch_no']
        name = request.form['name']
        contact = request.form['contact']
        password = request.form['password']

        if signup_employee(emp_code, branch_no, name, contact, password):
            return redirect('/login')
        else:
            error = "Employee already exists for this branch"

    return render_template('signup.html', error=error)

@app.route('/login', methods=['GET', 'POST'])

def login():
    error = None
    if request.method == 'POST':
        emp_code = request.form['emp_code']
        branch_no = request.form['branch_no']
        password = request.form['password']

        emp_name = login_employee(emp_code, branch_no, password)
        if emp_name:
            session['emp_code'] = emp_code
            session['branch_no'] = branch_no
            session['emp_name'] = emp_name
            return redirect('/form')
        else:
            error = "Invalid credentials"

    return render_template('login.html', error=error)

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/login')

@app.route('/form', methods=['GET', 'POST'])
def form():
    if 'emp_code' not in session or 'branch_no' not in session:
        return redirect('/login')

    error = None
    success = None
    if request.method == 'POST':
        name = request.form['name']
        branch_code = request.form['branch_code']
        account_head = request.form['account_head']
        account_number = request.form['account_number']
        date = request.form['date']
        mobile = request.form['mobile']

        if account_head not in ['21', '23']:
            error = "Account Head must be 21 or 23"
        else:
            result = save_form_data(
                session['emp_code'],
                session['branch_no'],
                name,
                branch_code,
                account_head,
                account_number,
                date,
                mobile
            )
            if result:
                success = "Data saved successfully!"
            else:
                error = "Mobile or Account Number already exists for this branch"

    return render_template('form.html', error=error, success=success)

@app.route('/previous')
def previous():
    if 'branch_no' not in session:
        return redirect('/login')
    data = get_branch_data(session['branch_no'])
    return render_template('previous.html', data=data)



@app.route('/delete/<int:id>')
def delete_entry_route(id):
    delete_entry(id)
    return redirect('/previous')


@app.route('/edit/<int:id>', methods=['POST'])
def edit_entry_route(id):
    name = request.form['name']
    account_head = request.form['account_head']
    account_number = request.form['account_number']
    mobile = request.form['mobile']
    update_entry(id, name, account_head, account_number, mobile)
    return redirect('/previous')


if __name__ == '__main__':
    app.run(debug=True)
