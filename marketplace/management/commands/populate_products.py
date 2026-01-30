from django.core.management.base import BaseCommand
from marketplace.models import Product


class Command(BaseCommand):
    help = 'Populate the marketplace with sample products'

    def handle(self, *args, **options):
        products_data = [
            {
                'title': 'Wireless Headphones',
                'price': 79.99,
                'description': 'High-quality wireless headphones with noise cancellation, 30-hour battery life, and premium sound quality. Perfect for music lovers and professionals.'
            },
            {
                'title': 'USB-C Cable',
                'price': 14.99,
                'description': 'Durable USB-C charging and data transfer cable. Compatible with all USB-C devices. 2-meter length with reinforced connectors.'
            },
            {
                'title': 'Phone Stand',
                'price': 19.99,
                'description': 'Adjustable phone stand for desk. Works with all phone sizes. Non-slip base and rotating design for optimal viewing angles.'
            },
            {
                'title': 'Portable Power Bank',
                'price': 39.99,
                'description': '20000mAh portable power bank with dual USB ports. Fast charging technology and LED display. Perfect for travel and daily use.'
            },
            {
                'title': 'Mechanical Keyboard',
                'price': 89.99,
                'description': 'Professional mechanical gaming keyboard with RGB backlighting. Mechanical switches for responsive typing and durable performance.'
            },
            {
                'title': 'Wireless Mouse',
                'price': 29.99,
                'description': 'Ergonomic wireless mouse with precision tracking. 2.4GHz connection, 18-month battery life, and comfortable grip design.'
            },
            {
                'title': 'Laptop Cooling Pad',
                'price': 34.99,
                'description': 'Laptop cooling pad with dual fans. Reduces heat and improves performance. Works with laptops up to 17 inches.'
            },
            {
                'title': 'HDMI Cable',
                'price': 9.99,
                'description': '4K HDMI 2.1 cable for high-quality video and audio transmission. Gold-plated connectors and 2-meter length.'
            },
            {
                'title': 'USB Hub',
                'price': 24.99,
                'description': '7-port USB 3.0 hub with fast data transfer and power delivery. Connect multiple devices simultaneously.'
            },
            {
                'title': 'Screen Protector',
                'price': 12.99,
                'description': 'Tempered glass screen protector for smartphones. Scratch-resistant, shock-proof, and ultra-clear visibility.'
            },
            {
                'title': 'Desk Lamp',
                'price': 44.99,
                'description': 'LED desk lamp with adjustable brightness and color temperature. USB charging port and touch control.'
            },
            {
                'title': 'Webcam HD',
                'price': 59.99,
                'description': '1080p HD webcam with auto-focus and built-in microphone. Perfect for video calls, streaming, and content creation.'
            },
        ]

        for product_data in products_data:
            product, created = Product.objects.get_or_create(
                title=product_data['title'],
                defaults={
                    'price': product_data['price'],
                    'description': product_data['description'],
                }
            )
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'✓ Created product: {product.title}')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'• Product already exists: {product.title}')
                )

        self.stdout.write(
            self.style.SUCCESS('\n✅ Successfully populated marketplace with sample products!')
        )
