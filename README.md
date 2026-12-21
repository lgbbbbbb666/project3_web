# Personal Blog — Django (Project 3)

A small personal blog built with Django. Visitors can read every post without
signing in; signed-in authors can publish new posts and edit only their own.

The visual direction is a quiet editorial page: warm paper, serif headings, one
terracotta accent, and a date-first index.

## What it does

- Public homepage introducing the author and listing **all posts newest first**,
  each with title, date and excerpt.
- Public article page with the full text.
- Two forms: **new post** (owner set from the signed-in user) and **edit post**
  (opens with the saved values and updates the same record).
- Ownership rule enforced on the server before the edit form is processed:
  a different account gets **403 Forbidden**, and nothing is saved.
- Django admin registered for `BlogPost`, used to create the first two posts.
- Custom 403 and 404 pages.

## Requirements

- Python 3.10+
- Django 5.2 (see `requirements.txt`)

## Run locally

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo      # optional: demo accounts + two starter posts
python manage.py runserver
```

Open <http://127.0.0.1:8000/>.

`seed_demo` creates three accounts, all with the password `blogdemo2026`:

| Username | Role | Purpose |
| --- | --- | --- |
| `admin` | superuser | Django admin, creates/inspects posts |
| `alex` | author | Owns the two starter posts |
| `kai` | second author | Used to demonstrate that another account cannot edit Alex's post |

To build the database exactly as described in the assignment instead, run
`python manage.py createsuperuser`, sign in at `/admin/`, and add two `BlogPost`
records there.

## URLs

| URL | Who | Result |
| --- | --- | --- |
| `/` | anyone | Author intro + all posts by date |
| `/posts/<id>/` | anyone | Full article |
| `/posts/new/` | signed-in | New post form; guest is redirected to sign in |
| `/posts/<id>/edit/` | post owner | Edit form; another account gets 403 |
| `/accounts/login/` | anyone | Sign in |
| `/admin/` | staff | Django admin |

## Project structure

```
personal-blog/
├── Blog/                 # project settings and root URLconf
├── blogs/                # the blog app
│   ├── models.py         # BlogPost: title, text, date_added, owner
│   ├── forms.py          # shared ModelForm for new/edit
│   ├── views.py          # public index/detail + protected new/edit
│   ├── admin.py          # BlogPost admin
│   ├── tests.py          # access-control tests
│   └── management/commands/seed_demo.py
├── templates/            # base, index, detail, form, login, 403, 404
├── static/css/site.css   # the whole visual design
├── requirements.txt
├── manage.py
└── README.md
```

## Data model

`BlogPost` has exactly the four fields required by the brief:

| Field | Type | Meaning |
| --- | --- | --- |
| `title` | `CharField(200)` | Article heading |
| `text` | `TextField` | Full article |
| `date_added` | `DateTimeField(auto_now_add=True)` | When it was created |
| `owner` | `ForeignKey(User)` | The user who wrote it |

## Access rules

| Who | Action | Result |
| --- | --- | --- |
| Guest | Open homepage / read a post | 200, all posts public |
| Guest | Open `/posts/new/` or an edit URL | Redirect to sign-in |
| Author (`alex`) | Publish, then edit the title | Same post updated, count unchanged |
| Other user (`kai`) | Try to edit Alex's post | 403, post unchanged |

The check lives in `blogs/views.py::edit_post`, before the form is bound:

```python
post = get_object_or_404(BlogPost, pk=pk)
if post.owner != request.user:
    raise PermissionDenied("Only the author can edit this post.")
```

## Tests

```bash
python manage.py test
```

Six tests cover public reading, guest redirects, owner assignment, owner
editing and the 403 case for a different account.

## Repository

- GitHub repository: <https://github.com/lgbbbbbb666/project3_web> (public, so
  the teaching team has access).
- `db.sqlite3` is intentionally ignored; a fresh clone reproduces the demo
  data with `python manage.py migrate && python manage.py seed_demo`.

## Notes and limitations

- SQLite is used for the local demo; no production deployment is required by
  the brief.
- `DEBUG = True` and the development `SECRET_KEY` are for local marking only.
- The blog is single-author in presentation, but the model and permissions
  support multiple authors.
