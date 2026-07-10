from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app = Flask(__name__)

# Database Connection
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",  # Ungaloda MySQL password-ai podunga
        database="library_db"
    )

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/issue_book', methods=['POST'])
def issue_book():
    s_name = request.form['student_name']
    b_title = request.form['book_title']
    days = int(request.form['issue_days'])
    
    # Fine calculation logic based on days
    if days == 5:
        fine = 0
    elif days == 10:
        fine = 20
    else:
        fine = 50

    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        query = "INSERT INTO book_logs (student_name, book_title, issue_days, fine_amount) VALUES (%s, %s, %s, %s)"
        cursor.execute(query, (s_name, b_title, days, fine))
        
        conn.commit()
        cursor.close()
        conn.close()
        
        msg = f"Success! '{b_title}' issued to {s_name}. Fine Charge: ₹{fine}"
        return render_template('index.html', success_msg=msg)
        
    except mysql.connector.Error as err:
        return f"Database Error: {err}"

@app.route('/dashboard')
def dashboard():
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        
        # Log records fetch panறது
        cursor.execute("SELECT * FROM book_logs ORDER BY issue_time DESC")
        logs = cursor.fetchall()
        
        # Total fine calculate panறது
        cursor.execute("SELECT SUM(fine_amount) as total_fine FROM book_logs")
        result = cursor.fetchone()
        total_fine = result['total_fine'] if result['total_fine'] else 0
        
        cursor.close()
        conn.close()
        
        return render_template('dashboard.html', logs=logs, total_fine=total_fine)
        
    except mysql.connector.Error as err:
        return f"Database Error: {err}"

if __name__ == '__main__':
    app.run(debug=True)