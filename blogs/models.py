from django.contrib.auth.models import User
from django.db import models
from django.urls import reverse


class BlogPost(models.Model):
    """One article on the blog.

    Every post belongs to exactly one user. The owner is set from the signed-in
    user when the post is created, and the edit view compares the signed-in user
    with this field before it touches the form.
    """

    title = models.CharField(max_length=200)
    text = models.TextField()
    date_added = models.DateTimeField(auto_now_add=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="blog_posts")

    class Meta:
        ordering = ["-date_added"]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("blogs:post_detail", args=[self.pk])
