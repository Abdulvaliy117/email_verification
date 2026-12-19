from django.core import signing


def generate_verification_token(user):
    return signing.dumps(
        user.pk,
        salt='email-verification'
    )


def verify_token(token):
    return signing.loads(
        token,
        salt='email-verification',
        max_age=60 * 60 * 24
    )