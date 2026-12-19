import resend

from django.conf import settings


def send_verification_email(user, verification_url):

    resend.api_key = settings.RESEND_API_KEY

    result = resend.Emails.send({
        "from": settings.DEFAULT_FROM_EMAIL,
        "to": ["abdulvaliys@gmail.com"],
        "subject": "Подтверждение электронной почты",
        "html": f"""
            <div style="font-family: Arial; padding: 25px;">
                <h2>Здравствуйте, {user.username}!</h2>

                <p>
                    Спасибо за регистрацию.
                    Для подтверждения электронной почты
                    нажмите на кнопку ниже.
                </p>

                <a href="{verification_url}"
                   style="
                   display: inline-block;
                   padding: 12px 24px;
                   background: #2563eb;
                   color: white;
                   text-decoration: none;
                   border-radius: 6px;
                   ">
                    Подтвердить Email
                </a>

                <p>
                    Ссылка действительна 24 часа.
                </p>
            </div>
        """
    })

    return result


