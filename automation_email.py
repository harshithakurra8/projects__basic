import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Email configuration
sender_email = "harshithachow24@gmail.com"
sender_password = "qlmm gzej xzpi juqb"  # Use an App Password, not your main password
receiver_email = "mrganeshramavath@gmail.com"

# Email content
subject = "Welcome to Our Service!"
body = """
Hi,

Thank you for signing up with us! We're excited to have you on board.

If you have any questions or need assistance, feel free to reply to this email.

Best regards,  
Your Company Name
"""

# Create MIME structure
message = MIMEMultipart()
message["From"] = sender_email
message["To"] = receiver_email
message["Subject"] = subject
message.attach(MIMEText(body, "plain"))

# Sending the email
try:
    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(sender_email, sender_password)
    server.send_message(message)
    print("Email sent successfully!")
except Exception as e:
    print(f"Failed to send email: {e}")
finally:
    server.quit()
