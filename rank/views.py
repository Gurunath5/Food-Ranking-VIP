from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Rank
from django.core.cache import cache
from django.conf import settings
import random
import uuid
import requests

def receptionist(request):
    return render(request, 'collect.html')


def bill(request):
    if request.method == "POST":
        name = request.POST.get('name')
        number = request.POST.get('number')

        try:
            bill_amount = int(float(request.POST.get('amount')))
        except:
            return HttpResponse("Invalid amount")

        rank, created = Rank.objects.get_or_create(
            number=number,
            defaults={'name': name, 'amount': bill_amount}
        )

        if not created:
            rank.amount += bill_amount
            rank.name = name
            rank.save()

        first_rank = Rank.objects.order_by('-amount').first()

        if first_rank and first_rank.number == number:

            if not rank.vip_token:
                rank.vip_token = str(uuid.uuid4())
                rank.save()

            otp = str(random.randint(100000, 999999))
            cache.set(f"otp_{number}", otp, timeout=300)

            response = send_otp(number, otp)

            print("OTP:", otp)
            print("SMS Response:", response)

        return redirect("receptionist")

    return render(request, 'collect.html')


def send_otp(phone, otp):
    url = "https://www.fast2sms.com/dev/bulkV2"

    payload = {
        "variables_values": otp,
        "route": "otp",
        "numbers": phone,
    }

    headers = {
        "authorization": settings.FAST2SMS_API_KEY,
        "Content-Type": "application/json"
    }

    response = requests.post(url, json=payload, headers=headers)
    return response.json()