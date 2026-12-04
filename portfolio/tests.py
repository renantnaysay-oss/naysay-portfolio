import json

from django.test import TestCase
from django.urls import reverse

from .models import ContactMessage


class RenantPortfolioTests(TestCase):
    def test_index_renders_all_required_sections_and_owner_info(self):
        response = self.client.get(reverse("index"))
        self.assertEqual(response.status_code, 200)
        # Owner info & contact details
        self.assertContains(response, "RENANT N. MATILLANO")
        self.assertContains(response, "renantnaysay@gmail.com")
        self.assertContains(response, "09811825635")
        # Typography
        self.assertContains(response, "Playfair+Display")
        self.assertContains(response, "Poppins")
        # Sections & headings
        self.assertContains(response, "Hello! Welcome to my")
        self.assertContains(response, "My Life as a")
        self.assertContains(response, "Activities I")
        # 4 Hobbies
        self.assertContains(response, "Basketball")
        self.assertContains(response, "Badminton")
        self.assertContains(response, "Singing")
        self.assertContains(response, "Dancing")
        # Toolkit categories & 7 tools
        self.assertContains(response, "Design")
        self.assertContains(response, "Development")
        self.assertContains(response, "Figma")
        self.assertContains(response, "Photoshop")
        self.assertContains(response, "Video Editing")
        self.assertContains(response, "Django")
        self.assertContains(response, "JavaScript")
        self.assertContains(response, "HTML")
        self.assertContains(response, "CSS")
        # Navigation links
        for nav_item in ["Home", "About", "Work", "Toolkit", "Contact"]:
            self.assertContains(response, nav_item)

    def test_contact_json_valid_submission_saves_message_to_sqlite(self):
        payload = {
            "name": "Maria Santos",
            "email": "maria@example.com",
            "subject": "Portfolio Inquiry",
            "message": "Hello Renant, your personal portfolio looks wonderful!",
            "website": "",
        }
        response = self.client.post(
            reverse("contact"),
            data=json.dumps(payload),
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertTrue(data["ok"])
        self.assertEqual(ContactMessage.objects.count(), 1)
        saved = ContactMessage.objects.first()
        self.assertEqual(saved.name, "Maria Santos")
        self.assertEqual(saved.email, "maria@example.com")
        self.assertEqual(saved.subject, "Portfolio Inquiry")

    def test_contact_form_standard_post_valid_submission(self):
        payload = {
            "name": "Juan Dela Cruz",
            "email": "juan@example.com",
            "subject": "School Collaboration",
            "message": "Hi Renant, let's collaborate on our next UI design activity!",
            "website": "",
        }
        response = self.client.post(reverse("contact"), data=payload)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(ContactMessage.objects.count(), 1)

    def test_contact_json_invalid_submission_returns_400(self):
        payload = {"name": "A", "email": "invalid-email", "message": "Hi"}
        response = self.client.post(
            reverse("contact"),
            data=json.dumps(payload),
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 400)
        self.assertFalse(response.json()["ok"])
        self.assertEqual(ContactMessage.objects.count(), 0)

    def test_contact_honeypot_blocks_spam_silently(self):
        payload = {
            "name": "Spam Bot",
            "email": "bot@example.com",
            "message": "Spam message content here",
            "website": "https://spambot.example.com",
        }
        response = self.client.post(
            reverse("contact"),
            data=json.dumps(payload),
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.json()["ok"])
        self.assertEqual(ContactMessage.objects.count(), 0)
