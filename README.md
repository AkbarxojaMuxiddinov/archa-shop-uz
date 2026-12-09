# Archa Shop UZ

[Live website](https://archa-shop-uz.vercel.app) · [Admin panel](https://archa-shop-uz.vercel.app/admin/)

A bilingual nursery catalog and landscape portfolio with a Gemini-powered AI garden advisor, built with Django and Django REST Framework.

Visitors can browse plants, search and filter the catalog, open product details, explore Instagram Reels, compare landscape photos before and after, and contact the nursery through Telegram or phone.

## AI garden advisor

Visitors can ask which plants suit their garden or how to care for them. Django sends the question and catalog context to Google Gemini. The assistant uses the visitor’s language and draws product recommendations from the nursery catalog.

For local use, run `python setup_gemini.py` and enter your own API key and model name. On a host, set `GEMINI_API_KEY` and `GEMINI_MODEL` as server environment variables.

## Screenshots

![Home page](docs/home.png)

![Product details](docs/product.png)

## Features

- Uzbek and Russian interface with editable Russian product text
- Product catalog with category filtering, search, sorting and browser-local favorites
- Product detail pages with photo galleries, prices, height and descriptions
- Landscape projects with an accessible before-and-after range slider
- Instagram Reels covers linked to their original videos
- Contact page with a map, opening hours and direct contact links
- Custom Django admin theme with image previews before saving
- Editable logo, home page collage, product images, project galleries and Reels covers
- Read-only REST API for public catalog data

## Stack

Python · Django · Django REST Framework · SQLite · HTML · CSS · JavaScript · Pillow

The website uses Django templates and DRF serializers to render database content. The REST API is also available independently under `/api/`. Catalog filtering and navigation run in the browser.

## Run locally

Use Python 3.10 or newer. The following commands work in Windows PowerShell.

```powershell
git clone https://github.com/AkbarxojaMuxiddinov/archa-shop-uz.git
cd archa-shop-uz
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py createsuperuser
.\.venv\Scripts\python.exe manage.py runserver
```

Open `http://127.0.0.1:8000/` for the website and `http://127.0.0.1:8000/admin/` for the admin panel.

Create categories, products and a Company record in the admin panel. Add the logo and contact information to Company. For the home page collage, upload the three home page images or select a project with a main image and two gallery images.

For before-and-after comparison, set the project's main image to the finished result and upload its earlier state into the Before image field.

The repository starts with an empty database. Screenshots show the locally populated demonstration. Uploaded media, local administrator accounts and the SQLite database are excluded from Git.

## Project structure

```text
catalog/
    models.py
    admin.py
    widgets.py
    pages.py
    views.py
    serializers.py
    urls.py
    migrations/
    tests.py
config/
    settings.py
    urls.py
frontend/
    index.html
    admin/
    static/frontend/
manage.py
requirements.txt
```

## API

| Endpoint | Purpose |
| --- | --- |
| `/api/categories/` | Active categories |
| `/api/products/` | Public product catalog |
| `/api/products/<slug>/` | Product details |
| `/api/projects/` | Landscape projects |
| `/api/services/` | Services |
| `/api/reels/` | Active Reels |
| `/api/company/` | Branding and contact information |

Product lists accept `category=<slug>`, `search=<text>`, `featured=true`, `ordering=price` and `page=2`.

## Validation

```powershell
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py test
```

The tests cover catalog visibility, category filtering, search, image serialization and restrictions on public API writes.

## Deployment configuration

Local development uses SQLite and Django's development server. Configure `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=0` and `DJANGO_ALLOWED_HOSTS` for deployment. Provide persistent media storage and static file serving for the chosen host.

Vercel deployment uses a dedicated Neon PostgreSQL database and Vercel Blob for uploaded images. Configure DATABASE_URL, DJANGO_SECRET_KEY and BLOB_STORE_URL in the production environment. The build runs migrations and Vercel collects static files.
