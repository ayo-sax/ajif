import json
import re

from django.conf import settings
from django.core.mail import EmailMessage
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import ensure_csrf_cookie
from django.views.decorators.http import require_POST

from .models import LoanApplication

MAX_PHOTO = 3 * 1024 * 1024  # 3 MB per image
PHOTO_FIELDS = ["applicant_photo", "guarantor_photo"]
SIGNATURE_FIELDS = [
    "applicant_signature",
    "guarantor_signature",
    "guarantor_undertaking_signature",
    "consent_signature",
]


def _find(data, ending):
    for k, v in data.items():
        if k.endswith(ending):
            return v
    return ""


@ensure_csrf_cookie
def form(request):
    return render(request, "loans/form.html")


@require_POST
def apply(request):
    if request.POST.get("botcheck"):
        return JsonResponse({"ref": "AJIF-00000"})  # silently drop bots
    try:
        data = json.loads(request.POST.get("data", "{}"))
    except json.JSONDecodeError:
        return JsonResponse({"error": "Bad form data."}, status=400)

    name = _find(data, "Full name")
    phone = _find(data, "Phone number")
    nin = _find(data, "NIN")
    bvn = _find(data, "BVN")
    if not name or not phone:
        return JsonResponse({"error": "Name and phone number are required."}, status=400)
    if not re.fullmatch(r"\d{11}", nin) or not re.fullmatch(r"\d{11}", bvn):
        return JsonResponse({"error": "NIN and BVN must be 11 digits."}, status=400)

    files = {}
    for key in PHOTO_FIELDS + SIGNATURE_FIELDS:
        f = request.FILES.get(key)
        if f:
            if not f.content_type.startswith("image/") or f.size > MAX_PHOTO:
                return JsonResponse({"error": "Photos must be images under 3 MB."}, status=400)
            files[key] = f
    if any(k not in files for k in SIGNATURE_FIELDS):
        return JsonResponse({"error": "Please upload all the signature photos."}, status=400)

    app = LoanApplication.objects.create(
        full_name=name[:150],
        phone=phone[:20],
        data=data,
        **files,
    )

    lines = [f"{k}: {v}" for k, v in data.items()]
    mail = EmailMessage(
        subject=f"New AJIF application {app.ref} – {name}",
        body="\n".join(lines),
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=[settings.OWNER_EMAIL],
    )
    for key in PHOTO_FIELDS + SIGNATURE_FIELDS:
        f = getattr(app, key)
        if f:
            mail.attach_file(f.path)
    try:
        mail.send()
    except Exception:
        pass  # application is saved either way; check it in /admin
    return JsonResponse({"ref": app.ref})
