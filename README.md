# Little Lemon API Guide

This project is a Django REST API for the Little Lemon capstone app. The goal of this README is to make endpoint review and manual testing straightforward for anyone opening the project.

## Project Location

The Django project lives in:

`littlelemon/`

Run Django commands from that directory.

## Quick Start

1. Change into the project directory:

```bash
cd littlelemon
```

2. Install dependencies if needed:

```bash
pip install django djangorestframework djoser mysqlclient
```

3. Update database settings in `littlelemon/settings.py` if your local MySQL credentials differ.

4. Apply migrations:

```bash
python manage.py migrate
```

5. Start the development server:

```bash
python manage.py runserver
```

Base URL during local development:

`http://127.0.0.1:8000`

## Authentication

The project uses token authentication for protected endpoints.

### Create a user

Djoser user registration endpoint:

`POST /auth/users/`

Example body:

```json
{
  "username": "reviewer",
  "password": "StrongPassword123",
  "email": "reviewer@example.com"
}
```

### Get an auth token

DRF token endpoint:

`POST /restaurant/api-token-auth/`

Example body:

```json
{
  "username": "reviewer",
  "password": "StrongPassword123"
}
```

Example response:

```json
{
  "token": "your_token_here"
}
```

Use the token in protected requests:

```http
Authorization: Token your_token_here
```

Note: Djoser token routes are also included under `/auth/`.

## API Endpoints

### Home Page

`GET /restaurant/`

Renders the template-based landing page.

### Menu Collection

`GET /restaurant/menu/`

Returns all menu items.

`POST /restaurant/menu/`

Creates a new menu item.

Example body:

```json
{
  "title": "Pasta",
  "price": "18.99",
  "inventory": 12
}
```

### Single Menu Item

`GET /restaurant/menu/<id>`

Returns one menu item.

`PUT /restaurant/menu/<id>`

Updates a menu item.

`DELETE /restaurant/menu/<id>`

Deletes a menu item.

Example:

`GET /restaurant/menu/1`

### Bookings

These routes are registered with a DRF router and require authentication.

`GET /restaurant/booking/tables/`

Returns all bookings.

`POST /restaurant/booking/tables/`

Creates a booking.

Example body:

```json
{
  "name": "Sam Reviewer",
  "no_of_guests": 4,
  "booking_date": "2026-03-24"
}
```

`GET /restaurant/booking/tables/<id>/`

Returns one booking.

`PUT /restaurant/booking/tables/<id>/`

Updates a booking.

`DELETE /restaurant/booking/tables/<id>/`

Deletes a booking.

## Suggested Review Flow

1. Register a user at `/auth/users/`.
2. Request a token from `/restaurant/api-token-auth/`.
3. Test public menu endpoints.
4. Test protected booking endpoints with the token header.

## Example cURL Requests

Get all menu items:

```bash
curl http://127.0.0.1:8000/restaurant/menu/
```

Create a menu item:

```bash
curl -X POST http://127.0.0.1:8000/restaurant/menu/ \
  -H "Content-Type: application/json" \
  -d '{"title":"Pizza","price":"19.99","inventory":8}'
```

Get a token:

```bash
curl -X POST http://127.0.0.1:8000/restaurant/api-token-auth/ \
  -H "Content-Type: application/json" \
  -d '{"username":"reviewer","password":"StrongPassword123"}'
```

Create a booking:

```bash
curl -X POST http://127.0.0.1:8000/restaurant/booking/tables/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Token your_token_here" \
  -d '{"name":"Sam Reviewer","no_of_guests":4,"booking_date":"2026-03-24"}'
```

## Tests

Run tests from the `littlelemon/` directory:

```bash
python manage.py test
```

Current automated tests in the repository cover:

- `GET /restaurant/menu/`
- `Menu.__str__()`
