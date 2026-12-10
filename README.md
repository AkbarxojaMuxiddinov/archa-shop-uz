# Archa Shop UZ

Backend for a plant nursery catalog, built with Django and Django REST Framework. It serves a read-only public API, an Uzbek-language admin panel for managing the catalog, and a Gemini-powered AI garden advisor.

## Features

- Categories and products with bilingual Uzbek and Russian fields, prices, height, origin, care notes and photo galleries
- Admin-managed home page buttons: title, Russian text, image, order and destination
- Site settings for contacts, social links and the map in a single record
- Read-only REST API with filtering, search, ordering and pagination
- AI garden advisor that answers plant selection and care questions using the live catalog
- Django admin translated into Uzbek, with image previews before saving
- PostgreSQL and Vercel Blob storage in production, SQLite locally

## Stack

Python · Django · Django REST Framework · PostgreSQL · Vercel Blob · Gemini API

## API

| Endpoint | Description |
|---|---|
| `GET /api/products/` | Products, with `?category=`, `?featured=true`, `?search=` and `?ordering=` |
| `GET /api/products/<slug>/` | Product details and gallery |
| `GET /api/categories/` | Active categories |
| `GET /api/company/` | Contact information |
| `POST /api/assistant/` | Ask the AI garden advisor: `{"question": "..."}` |

## AI garden advisor

Django sends the question together with catalog data to Google Gemini. The advisor answers in the user's language and recommends only products that exist in the catalog.

Set `GEMINI_API_KEY` and `GEMINI_MODEL` as environment variables, or create `.gemini-local.json` for local use:

```json
{"api_key": "your-key", "model": "gemini-3.5-flash-lite"}
```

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

Open `http://127.0.0.1:8000/admin/` for the admin panel and `http://127.0.0.1:8000/api/` for the API.

## Tests

```powershell
.\.venv\Scripts\python.exe manage.py test catalog
```
