# Archa Shop UZ

[Live website](https://archa-shop-uz.vercel.app) · [Admin panel](https://archa-shop-uz.vercel.app/admin/)

A mobile-first plant nursery catalog that opens like a mini app from the nursery's Instagram bio link. Built with Django and Django REST Framework, with a Gemini-powered AI garden advisor.

<p>
<img src="docs/home.webp" width="260" alt="Home page">
<img src="docs/catalog.webp" width="260" alt="Catalog">
<img src="docs/contact.webp" width="260" alt="Contact page">
</p>

## Features

- Link-in-bio style home page whose buttons are fully managed from the admin panel: title, Russian text, image, order and destination
- Product catalog with two-column cards, search, category chips, sorting and browser-local favorites
- Product pages with photo galleries, height, origin, care notes and a Telegram order button
- Contact page with phones, Telegram, Instagram, YouTube and a map
- Uzbek and Russian interface
- AI garden advisor that answers plant selection and care questions using the live catalog
- Custom Django admin theme in the site's colors, translated into Uzbek, with image previews before saving
- Read-only REST API for categories, products and contact data

## AI garden advisor

Django sends the visitor's question together with catalog data to Google Gemini. The advisor answers in the visitor's language and recommends only products that exist in the catalog.

Set `GEMINI_API_KEY` and `GEMINI_MODEL` as environment variables. For local use you can instead create `.gemini-local.json`:

```json
{"api_key": "your-key", "model": "gemini-3.5-flash-lite"}
```

## Stack

Python · Django · Django REST Framework · PostgreSQL (Neon) · Vercel Blob · HTML · CSS · JavaScript · Gemini API

## Run locally

```powershell
git clone https://github.com/AkbarxojaMuxiddinov/archa-shop-uz.git
cd archa-shop-uz
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py createsuperuser
.\.venv\Scripts\python.exe manage.py runserver
```

Open `http://127.0.0.1:8000/` for the website and `http://127.0.0.1:8000/admin/` for the admin panel. Locally the project uses SQLite. Migrations create the default home page buttons. Add categories, products and the site settings in the admin panel.

## API

| Endpoint | Description |
|---|---|
| `GET /api/products/` | Products, with `?category=`, `?featured=true` and `?search=` |
| `GET /api/products/<slug>/` | Product details and gallery |
| `GET /api/categories/` | Active categories |
| `GET /api/company/` | Contact information |
| `POST /api/assistant/` | Ask the AI garden advisor: `{"question": "..."}` |

## Tests

```powershell
.\.venv\Scripts\python.exe manage.py test catalog
```
