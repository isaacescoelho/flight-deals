import smtplib
import ssl

class NotificationManager:
    def __init__(self):
        self.my_gmail = "caasiautomaton@gmail.com"
        self.password = "vhsg ixzf aavp zxbh"

    def send_notification(self, cost, start, end, start_date, end_date):
        context = ssl._create_unverified_context()

        with smtplib.SMTP("smtp.gmail.com", 587) as connection:
            connection.starttls(context=context)
            connection.login(self.my_gmail, password=self.password)

            msg = f"Subject: Low Cost to {end} from {start}\n\n- Low price alert! Only ${cost} to fly from {start} to {end}, on {start_date} until {end_date}."
            connection.sendmail(self.my_gmail, "savio.coelho@gmail.com", msg)

notification_manager = NotificationManager()