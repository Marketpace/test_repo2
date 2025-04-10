import smtplib
from email.mime.text import MIMEText

# Параметри SMTP
mailhost = 'smtp.ukr.net'
fromaddr = '6737@ukr.net'
toaddrs = ['6737@ukr.net']
subject = 'Тестове повідомлення'
body = 'Це тестове повідомлення'

msg = MIMEText(body)
msg['Subject'] = subject
msg['From'] = fromaddr
msg['To'] = ', '.join(toaddrs)

try:
    with smtplib.SMTP_SSL(mailhost, 465) as server:
        server.login(fromaddr, 'ggED91tJUVmhjxeQ')  # Твій пароль для Gmail
        server.sendmail(fromaddr, toaddrs, msg.as_string())
        print("Тестове повідомлення надіслано успішно!")
except Exception as e:
    print(f"Помилка при відправці тестового повідомлення: {e}")