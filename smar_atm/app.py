"""
Smart ATM Banking Web System — Flask Application
Migrated from Flask + SQLite to Flask + MySQL (XAMPP)
"""

import os
import re
import random
from functools import wraps
from datetime import datetime

import mysql.connector  # type: ignore
from mysql.connector import Error  # type: ignore

from flask import (  # type: ignore
    Flask, render_template, request, redirect,
    url_for, session, g
)
from werkzeug.security import generate_password_hash, check_password_hash  # type: ignore

app = Flask(__name__)
app.secret_key = 'smart-atm-secret-key-change-in-production'

# ── MySQL Configuration (XAMPP defaults) ──────────────────────────
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',          # XAMPP MySQL default has no password
    'database': 'smart_atm',
    'port': 3306,
}

# ── Database helpers ──────────────────────────────────────────────

def get_db():
    """Get a MySQL connection for the current request."""
    if 'db' not in g:
        g.db = mysql.connector.connect(**DB_CONFIG)
    return g.db


@app.teardown_appcontext
def close_db(exception):
    db = g.pop('db', None)
    if db is not None and db.is_connected():
        db.close()


def init_db():
    """Create the database, tables, and seed demo data if needed."""
    # First, connect WITHOUT specifying a database to create it
    try:
        conn = mysql.connector.connect(
            host=DB_CONFIG['host'],
            user=DB_CONFIG['user'],
            password=DB_CONFIG['password'],
            port=DB_CONFIG['port'],
        )
        cursor = conn.cursor()
        cursor.execute("CREATE DATABASE IF NOT EXISTS smart_atm")
        cursor.close()
        conn.close()
    except Error as e:
        print(f"Error creating database: {e}")
        print("Make sure XAMPP MySQL is running!")
        return

    # Now connect to the database
    try:
        db = mysql.connector.connect(**DB_CONFIG)
        cursor = db.cursor()
    except Error as e:
        print(f"Error connecting to database: {e}")
        print("Make sure XAMPP MySQL is running!")
        return

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            account_number VARCHAR(20) NOT NULL UNIQUE,
            name VARCHAR(100) NOT NULL,
            pin VARCHAR(255) NOT NULL,
            balance DOUBLE DEFAULT 10000.00,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INT AUTO_INCREMENT PRIMARY KEY,
            user_id INT NOT NULL,
            type VARCHAR(50) NOT NULL,
            description VARCHAR(255),
            amount DOUBLE NOT NULL,
            date_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    # Seed demo users if table is empty
    cursor.execute("SELECT COUNT(*) FROM users")
    count = cursor.fetchone()[0]
    if count == 0:
        demo_users = [
            # Original 3 accounts
            ('100000000001', 'Rahul Sharma', '1234', 50000.00),
            ('100000000002', 'Priya Singh', '5678', 35000.00),
            ('100000000003', 'Amit Kumar', '4321', 75000.00),
            # 100 new accounts
            ('200000000001', 'Aarav Patel', '1001', 25000.00),
            ('200000000002', 'Vivaan Mehta', '1002', 42000.00),
            ('200000000003', 'Aditya Rao', '1003', 18500.00),
            ('200000000004', 'Vihaan Joshi', '1004', 67000.00),
            ('200000000005', 'Arjun Nair', '1005', 31000.00),
            ('200000000006', 'Sai Krishnan', '1006', 55000.00),
            ('200000000007', 'Reyansh Gupta', '1007', 8900.00),
            ('200000000008', 'Ayaan Desai', '1008', 92000.00),
            ('200000000009', 'Krishna Iyer', '1009', 47000.00),
            ('200000000010', 'Ishaan Reddy', '1010', 13000.00),
            ('200000000011', 'Shaurya Verma', '1011', 76000.00),
            ('200000000012', 'Atharva Kulkarni', '1012', 29000.00),
            ('200000000013', 'Advait Bhat', '1013', 61000.00),
            ('200000000014', 'Dhruv Chauhan', '1014', 5500.00),
            ('200000000015', 'Kabir Malhotra', '1015', 88000.00),
            ('200000000016', 'Ritvik Saxena', '1016', 34000.00),
            ('200000000017', 'Arnav Tiwari', '1017', 71000.00),
            ('200000000018', 'Rudra Pandey', '1018', 16000.00),
            ('200000000019', 'Parth Mishra', '1019', 53000.00),
            ('200000000020', 'Kian Agarwal', '1020', 97000.00),
            ('200000000021', 'Ananya Sharma', '1021', 22000.00),
            ('200000000022', 'Diya Kapoor', '1022', 45000.00),
            ('200000000023', 'Myra Chopra', '1023', 68000.00),
            ('200000000024', 'Sara Ali', '1024', 11000.00),
            ('200000000025', 'Aanya Banerjee', '1025', 84000.00),
            ('200000000026', 'Aadhya Mukherjee', '1026', 37000.00),
            ('200000000027', 'Ira Ghosh', '1027', 59000.00),
            ('200000000028', 'Navya Sinha', '1028', 7200.00),
            ('200000000029', 'Prisha Das', '1029', 93000.00),
            ('200000000030', 'Kiara Jain', '1030', 26000.00),
            ('200000000031', 'Riya Thakur', '1031', 64000.00),
            ('200000000032', 'Pihu Bhatt', '1032', 19000.00),
            ('200000000033', 'Avni Pillai', '1033', 52000.00),
            ('200000000034', 'Misha Sethi', '1034', 81000.00),
            ('200000000035', 'Zara Khan', '1035', 14000.00),
            ('200000000036', 'Anika Dubey', '1036', 73000.00),
            ('200000000037', 'Tara Menon', '1037', 38000.00),
            ('200000000038', 'Nisha Goyal', '1038', 56000.00),
            ('200000000039', 'Kavya Bajaj', '1039', 9100.00),
            ('200000000040', 'Sana Sheikh', '1040', 99000.00),
            ('200000000041', 'Rohan Srivastava', '1041', 23000.00),
            ('200000000042', 'Vikram Chandra', '1042', 48000.00),
            ('200000000043', 'Nikhil Bose', '1043', 65000.00),
            ('200000000044', 'Tanmay Hegde', '1044', 12000.00),
            ('200000000045', 'Manav Deshpande', '1045', 87000.00),
            ('200000000046', 'Harsh Rawat', '1046', 33000.00),
            ('200000000047', 'Yash Bhardwaj', '1047', 72000.00),
            ('200000000048', 'Dev Rathore', '1048', 17500.00),
            ('200000000049', 'Kunal Khatri', '1049', 54000.00),
            ('200000000050', 'Aakash Pant', '1050', 91000.00),
            ('200000000051', 'Siddharth Dixit', '1051', 28000.00),
            ('200000000052', 'Anshul Soni', '1052', 62000.00),
            ('200000000053', 'Gaurav Prasad', '1053', 6800.00),
            ('200000000054', 'Mohit Bisht', '1054', 85000.00),
            ('200000000055', 'Sahil Lal', '1055', 39000.00),
            ('200000000056', 'Tarun Arora', '1056', 58000.00),
            ('200000000057', 'Abhinav Tripathi', '1057', 15000.00),
            ('200000000058', 'Pranav Choudhary', '1058', 79000.00),
            ('200000000059', 'Rajat Gill', '1059', 41000.00),
            ('200000000060', 'Varun Kohli', '1060', 96000.00),
            ('200000000061', 'Neha Rajput', '1061', 20000.00),
            ('200000000062', 'Sneha Yadav', '1062', 44000.00),
            ('200000000063', 'Pooja Kaushal', '1063', 69000.00),
            ('200000000064', 'Meera Sundaram', '1064', 10000.00),
            ('200000000065', 'Swati Bhandari', '1065', 82000.00),
            ('200000000066', 'Shreya Naik', '1066', 36000.00),
            ('200000000067', 'Kriti Tandon', '1067', 57000.00),
            ('200000000068', 'Divya Luthra', '1068', 8100.00),
            ('200000000069', 'Anjali Madan', '1069', 94000.00),
            ('200000000070', 'Nikita Rastogi', '1070', 27000.00),
            ('200000000071', 'Deepak Narayan', '1071', 63000.00),
            ('200000000072', 'Akash Batra', '1072', 18000.00),
            ('200000000073', 'Sumit Mahajan', '1073', 51000.00),
            ('200000000074', 'Neeraj Grover', '1074', 83000.00),
            ('200000000075', 'Ankur Walia', '1075', 13500.00),
            ('200000000076', 'Vishal Oberoi', '1076', 74000.00),
            ('200000000077', 'Ramesh Shukla', '1077', 32000.00),
            ('200000000078', 'Suresh Khanna', '1078', 60000.00),
            ('200000000079', 'Manoj Sehgal', '1079', 9500.00),
            ('200000000080', 'Ajay Dhawan', '1080', 98000.00),
            ('200000000081', 'Pankaj Vyas', '1081', 24000.00),
            ('200000000082', 'Lalit Purohit', '1082', 46000.00),
            ('200000000083', 'Tushar Pathak', '1083', 66000.00),
            ('200000000084', 'Mukesh Bedi', '1084', 11500.00),
            ('200000000085', 'Santosh Kaul', '1085', 86000.00),
            ('200000000086', 'Rakesh More', '1086', 35000.00),
            ('200000000087', 'Dinesh Wagh', '1087', 70000.00),
            ('200000000088', 'Pramod Garg', '1088', 16500.00),
            ('200000000089', 'Jatin Dua', '1089', 55000.00),
            ('200000000090', 'Shyam Ahuja', '1090', 90000.00),
            ('200000000091', 'Preeti Monga', '1091', 21000.00),
            ('200000000092', 'Komal Saini', '1092', 43000.00),
            ('200000000093', 'Sunita Chadha', '1093', 67000.00),
            ('200000000094', 'Reena Bakshi', '1094', 10500.00),
            ('200000000095', 'Vandana Mittal', '1095', 80000.00),
            ('200000000096', 'Geeta Anand', '1096', 30000.00),
            ('200000000097', 'Rashmi Vohra', '1097', 56000.00),
            ('200000000098', 'Suman Talwar', '1098', 7500.00),
            ('200000000099', 'Jyoti Makhija', '1099', 95000.00),
            ('200000000100', 'Lata Chawla', '1100', 40000.00),
        ]
        for acc, name, pin, bal in demo_users:
            hashed = generate_password_hash(pin)
            cursor.execute(
                "INSERT INTO users (account_number, name, pin, balance) VALUES (%s, %s, %s, %s)",
                (acc, name, hashed, bal),
            )

        # Seed sample transactions for first user
        cursor.execute("SELECT id FROM users WHERE account_number = '100000000001'")
        uid = cursor.fetchone()[0]
        sample_txns = [
            (uid, 'withdrawal', 'ATM Cash Withdrawal', 2000.00),
            (uid, 'transfer', 'Transfer to Priya Singh', 5000.00),
            (uid, 'bill_payment', 'Electricity Bill Payment', 1500.00),
            (uid, 'deposit', 'Account Credit', 10000.00),
            (uid, 'withdrawal', 'ATM Cash Withdrawal', 3000.00),
        ]
        for u, t, d, a in sample_txns:
            cursor.execute(
                "INSERT INTO transactions (user_id, type, description, amount) VALUES (%s, %s, %s, %s)",
                (u, t, d, a),
            )

    db.commit()
    cursor.close()
    db.close()


# ── Auth helpers ──────────────────────────────────────────────────

def safe_check_pin(stored_pin, entered_pin, user_id=None):
    """Check a PIN against the stored value.
    Handles werkzeug hashes and plain-text PINs.
    """
    try:
        if not stored_pin:
            return False
        # Werkzeug hash (scrypt:, pbkdf2:, etc.)
        if any(stored_pin.startswith(prefix) for prefix in ('scrypt:', 'pbkdf2:', 'sha256:')):
            return check_password_hash(stored_pin, entered_pin)
        # Plain-text PIN fallback
        return stored_pin == entered_pin
    except Exception:
        # Last resort: direct comparison
        return stored_pin == entered_pin


def login_required(f):
    """Decorator — redirect to login if not authenticated."""
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated


def get_user_data(user_id):
    """Return a dict with id, account_number, name, balance."""
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute(
        "SELECT id, account_number, name, balance FROM users WHERE id = %s",
        (user_id,),
    )
    row = cursor.fetchone()
    cursor.close()
    # MySQL connector returns DOUBLE as decimal.Decimal; convert to float
    # so arithmetic with Python floats works correctly.
    if row and row.get('balance') is not None:
        row['balance'] = float(row['balance'])
    return row


# ── Jinja2 helpers ────────────────────────────────────────────────

@app.template_filter('format_currency')
def format_currency(value):
    """Format a number as Indian-style currency: 1,23,456.78"""
    try:
        return f"{float(value):,.2f}"
    except (ValueError, TypeError):
        return "0.00"


@app.template_filter('format_date')
def format_date(value):
    """Format a timestamp/datetime as 'dd Mon YYYY, hh:mm AM/PM'."""
    try:
        if isinstance(value, datetime):
            dt = value
        else:
            dt = datetime.strptime(str(value), '%Y-%m-%d %H:%M:%S')
        return dt.strftime('%d %b %Y, %I:%M %p')
    except Exception:
        return str(value)


@app.template_filter('format_date_short')
def format_date_short(value):
    """Format a timestamp/datetime as 'dd/mm/yy'."""
    try:
        if isinstance(value, datetime):
            dt = value
        else:
            dt = datetime.strptime(str(value), '%Y-%m-%d %H:%M:%S')
        return dt.strftime('%d/%m/%y')
    except Exception:
        return str(value)


# ── Routes ────────────────────────────────────────────────────────

@app.route('/')
def index():
    return render_template('index.html', page_title='Welcome')


@app.route('/login', methods=['GET', 'POST'])
def login():
    error = ''
    locked = False
    account_number = ''
    user_name = ''

    # Initialize attempts
    if 'login_attempts' not in session:
        session['login_attempts'] = 0

    if session['login_attempts'] >= 3:
        locked = True

    if request.method == 'POST':
        # Handle account number from index page
        if 'account_number' in request.form:
            account_number = request.form['account_number'].strip()
            session['temp_account'] = account_number

            db = get_db()
            cursor = db.cursor(dictionary=True)
            cursor.execute(
                "SELECT id, name FROM users WHERE account_number = %s",
                (account_number,),
            )
            row = cursor.fetchone()
            cursor.close()

            if row is None:
                error = 'Account not found. Please check your account number.'
                session['temp_account'] = ''
            else:
                session['temp_user_name'] = row['name']

        # Handle PIN verification
        if 'pin' in request.form and not locked:
            pin = request.form['pin']
            account_number = session.get('temp_account', '')

            if account_number and len(pin) == 4:
                db = get_db()
                cursor = db.cursor(dictionary=True)
                cursor.execute(
                    "SELECT id, name, pin FROM users WHERE account_number = %s",
                    (account_number,),
                )
                row = cursor.fetchone()
                cursor.close()

                if row:
                    if safe_check_pin(row['pin'], pin, user_id=row['id']):
                        # Success
                        session['login_attempts'] = 0
                        session['user_id'] = row['id']
                        session['user_name'] = row['name']
                        session['account_number'] = account_number
                        session.pop('temp_account', None)
                        session.pop('temp_user_name', None)
                        return redirect(url_for('dashboard'))
                    else:
                        session['login_attempts'] = session.get('login_attempts', 0) + 1
                        remaining = 3 - session['login_attempts']
                        if remaining > 0:
                            error = f"Incorrect PIN. {remaining} attempt(s) remaining."
                        else:
                            locked = True
            else:
                error = 'Please enter a valid 4-digit PIN.'

    account_number = session.get('temp_account', account_number)
    user_name = session.get('temp_user_name', '')

    return render_template(
        'login.html',
        page_title='Enter PIN',
        error=error,
        locked=locked,
        account_number=account_number,
        user_name=user_name,
        login_attempts=session.get('login_attempts', 0),
    )


@app.route('/dashboard')
@login_required
def dashboard():
    user = get_user_data(session['user_id'])
    return render_template('dashboard.html', page_title='Dashboard', user=user)


@app.route('/withdraw', methods=['GET', 'POST'])
@login_required
def withdraw():
    user = get_user_data(session['user_id'])
    success = None
    error = ''

    if request.method == 'POST':
        try:
            amount = float(request.form.get('amount', 0))
        except ValueError:
            amount = 0

        if amount <= 0:
            error = 'Please enter a valid amount.'
        elif amount > user['balance']:
            error = f"Insufficient balance. Your available balance is ₹{user['balance']:,.2f}"
        elif amount > 50000:
            error = 'Maximum withdrawal limit is ₹50,000 per transaction.'
        else:
            db = get_db()
            cursor = db.cursor()
            new_balance = user['balance'] - amount
            cursor.execute("UPDATE users SET balance = %s WHERE id = %s", (new_balance, session['user_id']))
            cursor.execute(
                "INSERT INTO transactions (user_id, type, description, amount) VALUES (%s, %s, %s, %s)",
                (session['user_id'], 'withdrawal', 'ATM Cash Withdrawal', amount),
            )
            db.commit()
            cursor.close()
            success = amount
            user = get_user_data(session['user_id'])

    return render_template(
        'withdraw.html', page_title='Cash Withdrawal',
        user=user, success=success, error=error,
    )


@app.route('/balance')
@login_required
def balance():
    user = get_user_data(session['user_id'])
    return render_template('balance.html', page_title='Balance Inquiry', user=user)


@app.route('/transfer', methods=['GET', 'POST'])
@login_required
def transfer():
    user = get_user_data(session['user_id'])
    success = None
    error = ''

    if request.method == 'POST':
        recipient_acc = request.form.get('recipient_account', '').strip()
        try:
            amount = float(request.form.get('amount', 0))
        except ValueError:
            amount = 0

        if not recipient_acc:
            error = 'Please enter a recipient account number.'
        elif recipient_acc == user['account_number']:
            error = 'You cannot transfer to your own account.'
        elif amount <= 0:
            error = 'Please enter a valid amount.'
        elif amount > user['balance']:
            error = f"Insufficient balance. Available: ₹{user['balance']:,.2f}"
        else:
            db = get_db()
            cursor = db.cursor(dictionary=True)
            cursor.execute(
                "SELECT id, name FROM users WHERE account_number = %s",
                (recipient_acc,),
            )
            recipient = cursor.fetchone()

            if recipient is None:
                error = 'Recipient account not found. Please verify the account number.'
                cursor.close()
            else:
                try:
                    cursor.close()
                    cursor = db.cursor()
                    # Deduct from sender
                    cursor.execute(
                        "UPDATE users SET balance = balance - %s WHERE id = %s",
                        (amount, session['user_id']),
                    )
                    # Add to receiver
                    cursor.execute(
                        "UPDATE users SET balance = balance + %s WHERE id = %s",
                        (amount, recipient['id']),
                    )
                    # Log sender transaction
                    desc = f"Transfer to {recipient['name']} ({recipient_acc})"
                    cursor.execute(
                        "INSERT INTO transactions (user_id, type, description, amount) VALUES (%s, %s, %s, %s)",
                        (session['user_id'], 'transfer', desc, amount),
                    )
                    # Log receiver transaction
                    desc_recv = f"Received from {user['name']} ({user['account_number']})"
                    cursor.execute(
                        "INSERT INTO transactions (user_id, type, description, amount) VALUES (%s, %s, %s, %s)",
                        (recipient['id'], 'credit', desc_recv, amount),
                    )
                    db.commit()
                    cursor.close()
                    success = {
                        'amount': amount,
                        'name': recipient['name'],
                        'acc': recipient_acc,
                    }
                    user = get_user_data(session['user_id'])
                except Exception:
                    db.rollback()
                    cursor.close()
                    error = 'Transfer failed. Please try again.'

    return render_template(
        'transfer.html', page_title='Fund Transfer',
        user=user, success=success, error=error,
    )


@app.route('/bill-payment', methods=['GET', 'POST'])
@login_required
def bill_payment():
    user = get_user_data(session['user_id'])
    success = None
    error = ''

    electricity_providers = [
        'TATA Power', 'Adani Electricity', 'BSES Rajdhani', 'BSES Yamuna',
        'MSEDCL', 'KSEB', 'BESCOM', 'CESC',
        'South Bihar Power Distribution Company Limited',
        'North Bihar Power Distribution Company Limited',
    ]
    mobile_operators = ['Jio', 'Airtel', 'Vi (Vodafone Idea)', 'BSNL']
    water_boards = [
        'Delhi Jal Board', 'BWSSB Bangalore', 'MCGM Mumbai',
        'Chennai Metro Water', 'PHED Rajasthan',
    ]

    if request.method == 'POST':
        bill_type = request.form.get('bill_type', '')
        try:
            amount = float(request.form.get('amount', 0))
        except ValueError:
            amount = 0
        provider = request.form.get('provider', '').strip()
        consumer_number = request.form.get('consumer_number', '').strip()
        mobile_number = request.form.get('mobile_number', '').strip()

        valid_types = ['electricity', 'mobile', 'water']

        if bill_type not in valid_types:
            error = 'Please select a valid bill type.'
        elif bill_type == 'electricity' and not consumer_number:
            error = 'Please enter your electricity consumer number.'
        elif bill_type == 'electricity' and not provider:
            error = 'Please select your electricity distribution company.'
        elif bill_type == 'mobile' and (not mobile_number or not re.match(r'^[6-9]\d{9}$', mobile_number)):
            error = 'Please enter a valid 10-digit mobile number.'
        elif bill_type == 'mobile' and not provider:
            error = 'Please select your SIM operator.'
        elif bill_type == 'water' and not consumer_number:
            error = 'Please enter your water consumer number.'
        elif bill_type == 'water' and not provider:
            error = 'Please select your water board.'
        elif amount <= 0:
            error = 'Please enter a valid amount.'
        elif amount > user['balance']:
            error = f"Insufficient balance. Available: ₹{user['balance']:,.2f}"
        else:
            db = get_db()
            cursor = db.cursor()
            cursor.execute(
                "UPDATE users SET balance = balance - %s WHERE id = %s",
                (amount, session['user_id']),
            )

            ref_number = mobile_number if bill_type == 'mobile' else consumer_number
            desc = f"{bill_type.capitalize()} Bill — {provider} — {ref_number}"

            cursor.execute(
                "INSERT INTO transactions (user_id, type, description, amount) VALUES (%s, %s, %s, %s)",
                (session['user_id'], 'bill_payment', desc, amount),
            )
            db.commit()
            cursor.close()

            success = {
                'type': bill_type,
                'amount': amount,
                'provider': provider,
                'ref_number': ref_number,
            }
            user = get_user_data(session['user_id'])

    return render_template(
        'bill_payment.html', page_title='Bill Payment',
        user=user, success=success, error=error,
        electricity_providers=electricity_providers,
        mobile_operators=mobile_operators,
        water_boards=water_boards,
    )


@app.route('/change-pin', methods=['GET', 'POST'])
@login_required
def change_pin():
    user = get_user_data(session['user_id'])
    success = False
    error = ''

    if request.method == 'POST':
        current_pin = request.form.get('current_pin', '')
        new_pin = request.form.get('new_pin', '')
        confirm_pin = request.form.get('confirm_pin', '')

        db = get_db()
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT pin FROM users WHERE id = %s", (session['user_id'],))
        row = cursor.fetchone()
        cursor.close()

        if len(current_pin) != 4 or not current_pin.isdigit():
            error = 'Current PIN must be a 4-digit number.'
        elif not safe_check_pin(row['pin'], current_pin, user_id=session['user_id']):
            error = 'Current PIN is incorrect.'
        elif len(new_pin) != 4 or not new_pin.isdigit():
            error = 'New PIN must be exactly 4 digits.'
        elif new_pin != confirm_pin:
            error = 'New PIN and confirmation do not match.'
        elif current_pin == new_pin:
            error = 'New PIN must be different from your current PIN.'
        else:
            hashed = generate_password_hash(new_pin)
            cursor = db.cursor()
            cursor.execute("UPDATE users SET pin = %s WHERE id = %s", (hashed, session['user_id']))
            db.commit()
            cursor.close()
            success = True

    return render_template(
        'change_pin.html', page_title='Change PIN',
        user=user, success=success, error=error,
    )


@app.route('/generate-pin', methods=['GET', 'POST'])
@login_required
def generate_pin():
    user = get_user_data(session['user_id'])
    generated_pin = ''
    success = False

    if request.method == 'POST':
        if 'confirm_pin' in request.form:
            new_pin = request.form['confirm_pin']
            hashed = generate_password_hash(new_pin)
            db = get_db()
            cursor = db.cursor()
            cursor.execute("UPDATE users SET pin = %s WHERE id = %s", (hashed, session['user_id']))
            db.commit()
            cursor.close()
            success = True
            generated_pin = new_pin
        else:
            generated_pin = str(random.randint(0, 9999)).zfill(4)

    return render_template(
        'generate_pin.html', page_title='Generate PIN',
        user=user, generated_pin=generated_pin, success=success,
    )


@app.route('/transactions')
@login_required
def transactions():
    user = get_user_data(session['user_id'])
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute(
        "SELECT type, description, amount, date_time FROM transactions WHERE user_id = %s ORDER BY date_time DESC LIMIT 10",
        (session['user_id'],),
    )
    txns = cursor.fetchall()
    cursor.close()

    return render_template(
        'transactions.html', page_title='Recent Transactions',
        user=user, transactions=txns,
    )


@app.route('/mini-statement')
@login_required
def mini_statement():
    user = get_user_data(session['user_id'])
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute(
        "SELECT type, description, amount, date_time FROM transactions WHERE user_id = %s ORDER BY date_time DESC LIMIT 5",
        (session['user_id'],),
    )
    txns = cursor.fetchall()
    cursor.close()

    return render_template(
        'mini_statement.html', page_title='Mini Statement',
        user=user, transactions=txns,
        now=datetime.now().strftime('%d %b %Y, %I:%M %p'),
    )


@app.route('/history')
@login_required
def history():
    user = get_user_data(session['user_id'])
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute(
        "SELECT type, description, amount, date_time FROM transactions WHERE user_id = %s ORDER BY date_time DESC",
        (session['user_id'],),
    )
    txns = cursor.fetchall()
    cursor.close()

    return render_template(
        'history.html', page_title='Account History',
        user=user, transactions=txns,
    )


@app.route('/settings')
@login_required
def settings():
    user = get_user_data(session['user_id'])
    return render_template('settings.html', page_title='Settings', user=user)


@app.route('/forgot-pin', methods=['GET', 'POST'])
def forgot_pin():
    error = ''
    success = False
    step = 'account'  # account → verify → reset → done

    if request.method == 'POST':
        action = request.form.get('action', '')

        if action == 'find_account':
            account_number = request.form.get('account_number', '').strip()
            if not account_number or len(account_number) != 12 or not account_number.isdigit():
                error = 'Please enter a valid 12-digit account number.'
            else:
                db = get_db()
                cursor = db.cursor(dictionary=True)
                cursor.execute(
                    "SELECT id, name FROM users WHERE account_number = %s",
                    (account_number,),
                )
                row = cursor.fetchone()
                cursor.close()
                if row is None:
                    error = 'Account not found. Please check your account number.'
                else:
                    session['reset_account'] = account_number
                    session['reset_user_id'] = row['id']
                    # Create masked name hint: "Ra***  Sh***"
                    name_str: str = str(row['name'])
                    parts = name_str.split()
                    masked_parts: list[str] = []
                    for p in parts:
                        if len(p) > 2:
                            masked_parts.append(p[0] + p[1] + '***')
                        else:
                            masked_parts.append(p)
                    masked = ' '.join(masked_parts)
                    session['reset_name_hint'] = masked
                    session['reset_full_name'] = row['name']
                    step = 'verify'

        elif action == 'verify_name':
            entered_name = request.form.get('name', '').strip()
            full_name = session.get('reset_full_name', '')
            if not entered_name:
                error = 'Please enter the account holder name.'
                step = 'verify'
            elif entered_name.lower() != full_name.lower():
                error = 'Name does not match our records. Please try again.'
                step = 'verify'
            else:
                session['reset_verified'] = True
                step = 'reset'

        elif action == 'reset_pin':
            if not session.get('reset_verified'):
                error = 'Unauthorized. Please start over.'
                step = 'account'
            else:
                new_pin = request.form.get('new_pin', '')
                confirm_pin = request.form.get('confirm_pin', '')
                if len(new_pin) != 4 or not new_pin.isdigit():
                    error = 'PIN must be exactly 4 digits.'
                    step = 'reset'
                elif new_pin != confirm_pin:
                    error = 'PINs do not match. Please try again.'
                    step = 'reset'
                else:
                    db = get_db()
                    cursor = db.cursor()
                    hashed = generate_password_hash(new_pin)
                    cursor.execute(
                        "UPDATE users SET pin = %s WHERE id = %s",
                        (hashed, session['reset_user_id']),
                    )
                    db.commit()
                    cursor.close()
                    success = True
                    step = 'done'
                    # Clean up session
                    session.pop('reset_account', None)
                    session.pop('reset_user_id', None)
                    session.pop('reset_name_hint', None)
                    session.pop('reset_full_name', None)
                    session.pop('reset_verified', None)
    else:
        # GET request — clean up any previous reset session
        session.pop('reset_account', None)
        session.pop('reset_user_id', None)
        session.pop('reset_name_hint', None)
        session.pop('reset_full_name', None)
        session.pop('reset_verified', None)

    # Determine step from session if not already set by POST
    if request.method == 'GET':
        step = 'account'
    elif step == 'account' and session.get('reset_account') and not session.get('reset_verified'):
        step = 'verify'
    elif session.get('reset_verified') and step != 'done':
        step = 'reset'

    return render_template(
        'forgot_pin.html',
        page_title='Forgot PIN',
        error=error,
        success=success,
        step=step,
        account_number=session.get('reset_account', ''),
        name_hint=session.get('reset_name_hint', ''),
    )


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))


# ── Main entry ────────────────────────────────────────────────────

if __name__ == '__main__':
    init_db()
    app.run(debug=True, port=5000)
