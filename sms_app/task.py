from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings


@shared_task
def send_faculty_credentials(email, username, password):

    send_mail(
        subject="Your Faculty Account Has Been Created",

        message=f"""
        Hello,

        Your faculty account has been created.

        Username: {username}
        password: {password}

        Please use the following link to set your password:

       

        Regards,
        School Administration
        """,

        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[email],
    )


    #  {setup_url}