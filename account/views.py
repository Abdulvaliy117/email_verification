
import logging

from django.shortcuts import render, redirect
from django.urls import reverse
from django.core import signing
from django.contrib.auth import get_user_model

from .forms import RegistrationForm
from .tokens import (
    generate_verification_token,
    verify_token
)
from .service import send_verification_email


logger = logging.getLogger(__name__)

User = get_user_model()


def register_view(request):

    if request.method == 'POST':
        form = RegistrationForm(request.POST)

        if form.is_valid():

            user = form.save(commit=False)
            user.is_verified = False
            user.save()

            token = generate_verification_token(user)

            verification_url = request.build_absolute_uri(
                reverse(
                    'verify_email',
                    kwargs={'token': token}
                )
            )

            try:
                result = send_verification_email(
                    user,
                    verification_url
                )

                logger.info(
                    "Verification email sent successfully: %s",
                    result
                )

            except Exception:
                logger.exception("RESEND EMAIL ERROR")

                user.delete()

                return render(
                    request,
                    'account/email_error.html'
                )

            return redirect('email_sent')

    else:
        form = RegistrationForm()

    return render(
        request,
        'account/register.html',
        {'form': form}
    )


def email_sent_view(request):
    return render(
        request,
        'account/email_sent.html'
    )


def verify_email_view(request, token):

    try:
        user_id = verify_token(token)
        user = User.objects.get(pk=user_id)

        if not user.is_verified:
            user.is_verified = True
            user.save(update_fields=['is_verified'])

        return render(
            request,
            'account/verify_success.html'
        )

    except (signing.BadSignature, signing.SignatureExpired, User.DoesNotExist):
        return render(
            request,
            'account/verify_error.html'
        )


def home_view(request):
    return render(
        request,
        'account/home.html'
    )
