import sqlite3
import bcrypt

def init_db():
    conn = sqlite3.connect('users.db')
    c = conn.cursor()

    # Employee table
    c.execute('''CREATE TABLE IF NOT EXISTS employees (
        emp_code TEXT,
        branch_no TEXT,
        name TEXT,
        contact TEXT,
        password TEXT,
        PRIMARY KEY (emp_code, branch_no)
    )''')

    # Account data table with ID
    c.execute('''CREATE TABLE IF NOT EXISTS account_data (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        emp_code TEXT,
        branch_no TEXT,
        name TEXT,
        branch_code TEXT,
        account_head TEXT,
        account_number TEXT UNIQUE,
        date TEXT,
        mobile TEXT,
        FOREIGN KEY (emp_code, branch_no) REFERENCES employees(emp_code, branch_no)
    )''')

    conn.commit()
    conn.close()

# Signup employee
def signup_employee(emp_code, branch_no, name, contact, password):
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    hashed_pw = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
    try:
        c.execute("INSERT INTO employees VALUES (?, ?, ?, ?, ?)", (emp_code, branch_no, name, contact, hashed_pw))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()

# Login employee
def login_employee(emp_code, branch_no, password):
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute("SELECT name, password FROM employees WHERE emp_code = ? AND branch_no = ?", (emp_code, branch_no))
    data = c.fetchone()
    conn.close()
    if data and bcrypt.checkpw(password.encode(), data[1]):
        return data[0]  # return name
    return None

# Save form data
def save_form_data(emp_code, branch_no, name, branch_code, account_head, account_number, date, mobile):
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    try:
        c.execute('''INSERT INTO account_data 
                     (emp_code, branch_no, name, branch_code, account_head, account_number, date, mobile) 
                     VALUES (?, ?, ?, ?, ?, ?, ?, ?)''',
                  (emp_code, branch_no, name, branch_code, account_head, account_number, date, mobile))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()

# Get data for current branch only (with ID)
def get_branch_data(branch_no):
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute('''SELECT id, name, branch_code, account_head, account_number, date, mobile 
                 FROM account_data 
                 WHERE branch_no = ? 
                 ORDER BY date DESC''', (branch_no,))
    data = c.fetchall()
    conn.close()
    return data

# Delete entry by ID
def delete_entry(id):
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute("DELETE FROM account_data WHERE id = ?", (id,))
    conn.commit()
    conn.close()

# Update entry by ID
def update_entry(id, name, account_head, account_number, mobile):
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute('''UPDATE account_data 
                 SET name = ?, account_head = ?, account_number = ?, mobile = ? 
                 WHERE id = ?''',
              (name, account_head, account_number, mobile, id))
    conn.commit()
    conn.close()
