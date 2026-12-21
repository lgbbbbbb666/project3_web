from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404, redirect, render

from .forms import BlogPostForm
from .models import BlogPost


def home(request):
    """Public homepage: who the author is, then every post by date."""
    posts = BlogPost.objects.select_related("owner").order_by("-date_added")
    return render(request, "blogs/index.html", {"posts": posts})


def post_detail(request, pk):
    """Public article page. Guests can read every post."""
    post = get_object_or_404(BlogPost.objects.select_related("owner"), pk=pk)
    return render(request, "blogs/post_detail.html", {"post": post})


@login_required
def new_post(request):
    """Create a post and make the signed-in user its owner."""
    if request.method == "POST":
        form = BlogPostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.owner = request.user
            post.save()
            messages.success(request, "Your post is live.")
            return redirect(post)
    else:
        form = BlogPostForm()

    return render(
        request,
        "blogs/post_form.html",
        {"form": form, "mode": "new"},
    )


@login_required
def edit_post(request, pk):
    """Edit an existing post, but only if the signed-in user owns it.

    The ownership check happens before the form is bound or validated, so a
    different account can never process a change to someone else's article.
    """
    post = get_object_or_404(BlogPost, pk=pk)

    if post.owner != request.user:
        raise PermissionDenied("Only the author can edit this post.")

    if request.method == "POST":
        form = BlogPostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, "Changes saved.")
            return redirect(post)
    else:
        form = BlogPostForm(instance=post)

    return render(
        request,
        "blogs/post_form.html",
        {"form": form, "mode": "edit", "post": post},
    )
