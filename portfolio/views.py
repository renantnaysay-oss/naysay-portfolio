import json
import logging

from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.views.decorators.http import require_GET, require_POST

from . import content
from .forms import ContactForm

logger = logging.getLogger(__name__)


def _context(form=None):
    all_tools = []
    for cat in content.TOOLKIT_CATEGORIES:
        all_tools.extend(cat["tools"])
    return {
        "site": content.SITE,
        "student_pillars": content.STUDENT_PILLARS,
        "facts": content.FACTS,
        "hobbies": content.HOBBIES,
        "projects": content.PROJECTS,
        "toolkit_categories": content.TOOLKIT_CATEGORIES,
        "tools": all_tools,
        "form": form or ContactForm(),
    }


@require_GET
def index(request):
    return render(request, "portfolio/index.html", _context())


def _client_ip(request):
    forwarded = request.META.get("HTTP_X_FORWARDED_FOR", "")
    if forwarded:
        return forwarded.split(",")[0].strip() or None
    return request.META.get("REMOTE_ADDR") or None


def _notify(msg):
    """Send an optional email notification when SMTP is configured."""
    try:
        subject_line = (
            f"Portfolio message from {msg.name}: {msg.subject}"
            if msg.subject
            else f"New portfolio message from {msg.name}"
        )
        send_mail(
            subject=subject_line,
            message=f"From: {msg.name} <{msg.email}>\nSubject: {msg.subject or '(None)'}\n\n{msg.message}",
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[settings.CONTACT_RECIPIENT],
            fail_silently=True,
        )
    except Exception:
        logger.exception("Could not send contact notification")


@require_POST
def contact(request):
    wants_json = (request.content_type or "").startswith("application/json")

    if wants_json:
        try:
            data = json.loads(request.body or b"{}")
            if not isinstance(data, dict):
                raise ValueError
        except ValueError:
            return JsonResponse({"ok": False, "error": "Invalid request payload."}, status=400)
    else:
        data = request.POST

    form = ContactForm(data)

    # Honeypot spam check: pretend success without writing to SQLite
    if form.is_spam():
        if wants_json:
            return JsonResponse({"ok": True})
        messages.success(request, "Thank you for reaching out! Your message has been sent.")
        return redirect("/#contact")

    if form.is_valid():
        msg = form.save(commit=False)
        msg.ip_address = _client_ip(request)
        msg.user_agent = request.META.get("HTTP_USER_AGENT", "")[:300]
        msg.save()
        _notify(msg)
        if wants_json:
            return JsonResponse(
                {
                    "ok": True,
                    "message": "Thank you for reaching out! Your message has been saved.",
                }
            )
        messages.success(request, "Thank you for reaching out! Your message has been sent.")
        return redirect("/#contact")

    first_error = next(iter(form.errors.values()))[0]
    if wants_json:
        return JsonResponse(
            {"ok": False, "error": first_error, "errors": form.errors},
            status=400,
        )
    return render(request, "portfolio/index.html", _context(form), status=400)
