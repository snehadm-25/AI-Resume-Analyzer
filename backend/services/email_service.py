import os

def send_welcome_email(user_email: str, user_name: str):
    """
    Simulates sending a welcome email by printing it to the terminal.
    In a real production environment, this would connect to an SMTP server 
    (e.g., using smtplib) or an email API like SendGrid/Mailgun.
    """
    name = user_name if user_name else user_email.split('@')[0]
    
    email_content = f"""
{'='*50}
[SIMULATED EMAIL SYSTEM]
To: {user_email}
Subject: Welcome to ResumeAI!

Hi {name},

Thank you for creating an account with ResumeAI. 
We're excited to help you land your next big role by optimizing your resume!

If you have any questions, feel free to reply to this email.

Best regards,
The ResumeAI Team
{'='*50}
"""
    print(email_content)
    return True
