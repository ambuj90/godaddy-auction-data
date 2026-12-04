# Domain Auction Tracker (Django + Channels)

A Django app that **scrapes domain-auction listings** (Requests + BeautifulSoup), stores them in a Django model, refreshes them with background tasks, and **pushes live updates to the browser over WebSockets** with Django Channels.

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?logo=django&logoColor=white)
![Channels](https://img.shields.io/badge/Django_Channels-WebSockets-44B78B)
![BeautifulSoup](https://img.shields.io/badge/BeautifulSoup-scraping-306998)

## Structure

```
auctions/
├── scraper.py      Requests + BeautifulSoup scraper → Auction model
├── tasks.py        background tasks (django-background-tasks) → channel layer broadcast
├── consumers.py    WebSocket consumer
├── routing.py      WebSocket routes
├── models.py       Auction
└── templates/      auction list views
myproject/          settings, ASGI config (in-memory channel layer for dev; Redis for production)
```

## Run locally

```bash
pip install django channels django-background-tasks requests beautifulsoup4
python manage.py migrate
python manage.py runserver
python manage.py process_tasks   # in a second terminal, runs background jobs
```

---

Built by [Ambuj Sharma](https://ambujsharma.com)
