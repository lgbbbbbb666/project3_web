from django.conf import settings


def blog_author(request):
    """Make the blog identity available to every template, including 403/404."""
    return {"author": settings.BLOG_AUTHOR}
