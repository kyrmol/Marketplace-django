from django.test import TestCase
from .models import Product


class ProductModelTest(TestCase):
    def setUp(self):
        Product.objects.create(
            title='Test Product',
            price=10.00,
            description='Test Description'
        )

    def test_product_creation(self):
        product = Product.objects.get(title='Test Product')
        self.assertEqual(str(product), 'Test Product')
        self.assertEqual(product.price, 10.00)


class ProductViewTest(TestCase):
    def setUp(self):
        Product.objects.create(
            title='Product 1',
            price=15.99,
            description='Description 1'
        )

    def test_index_view(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Product 1')

    def test_detail_view(self):
        product = Product.objects.get(title='Product 1')
        response = self.client.get(f'/product/{product.pk}/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Product 1')

