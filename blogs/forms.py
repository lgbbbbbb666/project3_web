from django import forms

from .models import BlogPost


class BlogPostForm(forms.ModelForm):
    """Shared form for creating and editing a post.

    The owner is deliberately not a form field: it comes from request.user in
    the view, so a visitor cannot post on someone else's behalf.
    """

    class Meta:
        model = BlogPost
        fields = ["title", "text"]
        widgets = {
            "title": forms.TextInput(
                attrs={
                    "class": "input",
                    "placeholder": "Give your post a title",
                    "autocomplete": "off",
                }
            ),
            "text": forms.Textarea(
                attrs={
                    "class": "input textarea",
                    "placeholder": "Write the full article here. Blank lines become paragraphs.",
                    "rows": 14,
                }
            ),
        }
        labels = {
            "title": "Title",
            "text": "Article",
        }

    def clean_title(self):
        title = self.cleaned_data["title"].strip()
        if not title:
            raise forms.ValidationError("A title is required.")
        return title

    def clean_text(self):
        text = self.cleaned_data["text"].strip()
        if not text:
            raise forms.ValidationError("The article cannot be empty.")
        return text
