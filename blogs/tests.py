from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import BlogPost


class BlogPostAccessTests(TestCase):
    def setUp(self):
        self.alex = User.objects.create_user(
            "alex", password="demo-pass-2026", first_name="Alex", last_name="Lin"
        )
        self.kai = User.objects.create_user(
            "kai", password="demo-pass-2026", first_name="Kai", last_name="Chen"
        )
        self.post = BlogPost.objects.create(
            title="Why I started this blog",
            text="A short first post.",
            owner=self.alex,
        )

    def test_homepage_is_public_and_lists_posts(self):
        response = self.client.get(reverse("blogs:home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Why I started this blog")
        self.assertContains(response, "Alex Lin")

    def test_detail_is_public(self):
        response = self.client.get(self.post.get_absolute_url())
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "A short first post.")

    def test_guest_cannot_open_new_post_form(self):
        response = self.client.get(reverse("blogs:new_post"))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("login"), response.url)

    def test_new_post_owner_is_the_signed_in_user(self):
        self.client.force_login(self.alex)
        response = self.client.post(
            reverse("blogs:new_post"),
            {"title": "A second post", "text": "Body text."},
        )
        self.assertEqual(response.status_code, 302)
        created = BlogPost.objects.get(title="A second post")
        self.assertEqual(created.owner, self.alex)
        self.assertEqual(BlogPost.objects.count(), 2)

    def test_owner_can_edit_the_same_post(self):
        self.client.force_login(self.alex)
        response = self.client.post(
            reverse("blogs:edit_post", args=[self.post.pk]),
            {"title": "A better title", "text": self.post.text},
        )
        self.assertEqual(response.status_code, 302)
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, "A better title")
        self.assertEqual(BlogPost.objects.count(), 1)

    def test_other_user_cannot_edit_the_post(self):
        self.client.force_login(self.kai)
        response = self.client.post(
            reverse("blogs:edit_post", args=[self.post.pk]),
            {"title": "Hijacked title", "text": "Changed by someone else."},
        )
        self.assertEqual(response.status_code, 403)
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, "Why I started this blog")
        self.assertEqual(self.post.text, "A short first post.")
