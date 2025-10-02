Furnish — Minimal Premium Furniture Django Project
================================================

This skeleton provides a local Django project tailored to the requested design:
- Django backend with models for Product, Collection, CartItem, Order, ContactMessage
- Authentication via Django's built-in system
- Pages: home, shop, product detail, cart, orders, about, contact, login
- Responsive, accessible templates and a warm wood-toned theme (static/css/styles.css)

Quick start (local)
-------------------
1. Create virtualenv and install requirements:
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt

2. Apply migrations and create a superuser:
   python manage.py migrate
   python manage.py createsuperuser

3. Run development server:
   python manage.py runserver

4. Open http://127.0.0.1:8000/

Notes
-----
- This is a functional skeleton. Replace placeholder images under static/images or configure MEDIA settings to serve uploaded images.
- For production, set DEBUG=False and configure SECRET_KEY, ALLOWED_HOSTS, static/media hosting, and proper database.
