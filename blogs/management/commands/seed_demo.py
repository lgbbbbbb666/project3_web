"""Create the demo accounts and the two starter posts.

Usage:
    python manage.py seed_demo
"""

from django.contrib.auth.models import User
from django.core.management.base import BaseCommand

from blogs.models import BlogPost

DEMO_PASSWORD = "blogdemo2026"

POSTS = [
    {
        "title": "Why I started this blog",
        "text": (
            "I made this blog for a practical reason: I keep forgetting what I learn. "
            "A Python idea that felt obvious in class can look foreign a week later, and "
            "rewriting it in my own words is the quickest way to find out whether I "
            "actually understood it.\n\n"
            "The second reason is smaller. I like reading other students' notes, especially "
            "the ones that admit what went wrong. So this is my version of that: short "
            "posts about coursework, small projects, and the bugs that took longer than "
            "they should have.\n\n"
            "There is no schedule and no theme beyond that. If a post helps one person "
            "save an evening, it has done its job."
        ),
    },
    {
        "title": "Three habits that keep my code readable",
        "text": (
            "Readable code is mostly a set of small habits, not a talent. Three of mine "
            "have survived a semester of assignments.\n\n"
            "Name things after what they mean, not what they are. A variable called "
            "pending_posts tells the next reader more than a list called data, even if "
            "both hold the same objects.\n\n"
            "Keep one function responsible for one decision. When a function both checks "
            "a permission and saves a form, a bug in either place looks the same from the "
            "outside. Splitting the work makes the failure obvious.\n\n"
            "Finally, write the commit message for the person who will debug it at 1 a.m. "
            "That person is usually me."
        ),
    },
]


class Command(BaseCommand):
    help = "Create demo accounts (admin, alex, kai) and two starter posts."

    def handle(self, *args, **options):
        admin, created = User.objects.get_or_create(
            username="admin",
            defaults={"email": "admin@example.com", "is_staff": True, "is_superuser": True},
        )
        if created:
            admin.set_password(DEMO_PASSWORD)
            admin.save()
            self.stdout.write("Created superuser: admin")

        alex, created = User.objects.get_or_create(
            username="alex",
            defaults={"first_name": "Alex", "last_name": "Lin", "email": "alex@example.com"},
        )
        if created:
            alex.set_password(DEMO_PASSWORD)
            alex.save()
            self.stdout.write("Created author account: alex")

        kai, created = User.objects.get_or_create(
            username="kai",
            defaults={"first_name": "Kai", "last_name": "Chen", "email": "kai@example.com"},
        )
        if created:
            kai.set_password(DEMO_PASSWORD)
            kai.save()
            self.stdout.write("Created second account: kai")

        if BlogPost.objects.exists():
            self.stdout.write("Posts already exist; starter posts were not added.")
        else:
            for item in POSTS:
                BlogPost.objects.create(owner=alex, **item)
            self.stdout.write(f"Created {len(POSTS)} starter posts for alex.")

        self.stdout.write(
            self.style.SUCCESS(
                f"Demo ready. Every account uses the password: {DEMO_PASSWORD}"
            )
        )
