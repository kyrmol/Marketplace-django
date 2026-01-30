<img width="1175" height="824" alt="image" src="https://github.com/user-attachments/assets/9b0d9ba6-0005-446d-a384-133917675a4c" />
<img width="1175" height="824" alt="image" src="https://github.com/user-attachments/assets/95d4962f-fed7-4e44-89aa-1205f1e2cf25" />

# Django Marketplace Setup Guide

## Installation & Setup

### 1. Install Required Package

```bash
pip install Pillow
```

Pillow is required for image uploading functionality.

### 2. Run Migrations

```bash
python manage.py migrate
```

### 3. Create a Superuser

```bash
python manage.py createsuperuser
```

### 4. Run the Development Server

```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

## Project Structure

```
marketplace/
├── models.py           # Product model with title, price, description, image
├── views.py            # Index and Detail views
├── urls.py             # URL routing
├── admin.py            # Admin interface configuration
└── templates/
    └── marketplace/
        ├── index.html      # Homepage listing all products
        └── detail.html     # Product detail page
```

## Features

- **Product Listing**: View all products on the homepage with grid layout
- **Product Details**: Click on any product to see full details including description and date created
- **Image Upload**: Upload product images through the Django admin
- **Responsive Design**: Works on mobile and desktop devices
- **Admin Interface**: Manage products through `/admin/`

## Adding Products

1. Go to `http://127.0.0.1:8000/admin/`
2. Log in with your superuser credentials
3. Click on "Products" in the Marketplace section
4. Click "Add Product"
5. Fill in the details:
   - **Title**: Product name
   - **Price**: Product price (e.g., 19.99)
   - **Description**: Detailed product description
   - **Image**: Upload a product image (optional)
6. Click "Save"

## URLs

- `/` - Homepage listing all products
- `/product/<id>/` - Product detail page
- `/admin/` - Admin interface

## Database

The project uses SQLite3 (db.sqlite3) by default. To reset the database:

```bash
rm db.sqlite3
python manage.py migrate
python manage.py createsuperuser
```

## Customization

### Change Styling

Edit the CSS in:

- `marketplace/templates/marketplace/index.html` - Homepage styles
- `marketplace/templates/marketplace/detail.html` - Detail page styles

### Add More Fields

1. Update the Product model in `marketplace/models.py`
2. Create a new migration: `python manage.py makemigrations`
3. Apply migration: `python manage.py migrate`
4. Update templates as needed

## Testing

Run the test suite:

```bash
python manage.py test marketplace
```

This includes tests for:

- Product model creation
- Index view functionality
- Detail view functionality
