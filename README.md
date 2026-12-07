
# Site Builder

A Django-based web application for creating and managing online product catalogs.

## Features
- User registration and login
- Create and manage personal catalogs
- Custom catalog name, description and banner
- Create and manage categories
- Add, edit and delete products
- Upload up to two images per product
- Public catalog pages with unique URLs
- Browse products by category
- Product details
- REST API

## Technologies
- Python
- Django
- Django REST Framework
- HTML
- CSS
- PostgreSQL
- SQLite
- WhiteNoise
- Gunicorn
- Render

## Installation

Clone the repository:

    git clone https://github.com/NinaNPavlova/Site_builder.git

Install dependencies:

    pip install -r requirements.txt

Apply migrations:

    python manage.py migrate

Run the development server:

    python manage.py runserver

## Live Application

https://site-builder-b3b8.onrender.com/

## Project Structure

- accounts – user authentication
- catalogs – catalogs and categories
- products – products and images
- dashboard – management dashboard
- core – homepage
- config – project settings

## Author

Nina Pavlova
