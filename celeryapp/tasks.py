from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings

@shared_task(bind=True)
def send_email_task(self):
    mail_subject = "Hi from Celery"
    message = "I have completed this task by celery!"
    to_email='anusreeprakash730@gmail.com'
    send_mail(
        subject=mail_subject,
        message=message,
        from_email=settings.EMAIL_HOST_USER,
        recipient_list=[to_email],
        fail_silently=False,
    )
    return "Email sent successfully"