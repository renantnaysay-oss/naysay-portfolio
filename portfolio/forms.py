from django import forms

from .models import ContactMessage


class ContactForm(forms.ModelForm):
    # Honeypot field: hidden from human visitors.
    website = forms.CharField(required=False)

    class Meta:
        model = ContactMessage
        fields = ["name", "email", "subject", "message"]
        error_messages = {
            "name": {"required": "Please tell me your name."},
            "email": {
                "required": "Please add your email address.",
                "invalid": "Please enter a valid email address.",
            },
            "message": {"required": "Please write a short message."},
        }

    def clean_name(self):
        name = (self.cleaned_data.get("name") or "").strip()
        if len(name) < 2:
            raise forms.ValidationError("Please tell me your name.")
        return name

    def clean_subject(self):
        return (self.cleaned_data.get("subject") or "").strip()

    def clean_message(self):
        message = (self.cleaned_data.get("message") or "").strip()
        if len(message) < 5:
            raise forms.ValidationError("Your message is a little too short.")
        return message

    def is_spam(self):
        return bool((self.data.get("website") or "").strip())
