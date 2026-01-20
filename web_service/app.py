from flask import Flask, render_template, request
from flask_mail import Mail, Message
import os

app = Flask(__name__)

# Email Settings (Fill these in to send real emails)
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 465
app.config['MAIL_USERNAME'] = 'YOUR_EMAIL@gmail.com'
app.config['MAIL_PASSWORD'] = 'YOUR_16_CHARACTER_APP_PASSWORD'
app.config['MAIL_USE_SSL'] = True
mail = Mail(app)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    try:
        # 1. Get data from form
        file = request.files['file']
        weights = request.form['weights']
        impacts = request.form['impacts']
        email_recipient = request.form['email']

        # 2. Save the uploaded file
        input_path = "temp_data.csv"
        output_path = "result.csv"
        file.save(input_path)

        # 3. INTERNAL CALL (Fixes "No module named" error)
        # Assuming your folder with topsis.py is named 'topsis_bin'
        try:
            from topsis_bin.topsis import main_logic
            main_logic(input_path, weights, impacts, output_path)
        except ImportError:
            # Fallback: If running from outside, try to use the system command
            import os
            os.system(f'topsis {input_path} "{weights}" "{impacts}" {output_path}')

        # 4. SEND THE EMAIL
        msg = Message("TOPSIS Results - Khushnoor Kaur",
                      sender=app.config['MAIL_USERNAME'],
                      recipients=[email_recipient])
        msg.body = "Hello, please find your processed TOPSIS results attached."
        
        with app.open_resource(output_path) as fp:
            msg.attach(output_path, "text/csv", fp.read())

        mail.send(msg)
        return f"<h2 style='color:green;'>SUCCESS: Results sent to {email_recipient}!</h2>"

    except Exception as e:
        # This will now tell you exactly WHY the file wasn't created
        return f"<h2 style='color:red;'>Error during processing: {str(e)}</h2>"

if __name__ == '__main__':
    app.run(debug=True)