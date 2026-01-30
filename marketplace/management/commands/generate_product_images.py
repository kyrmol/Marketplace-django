from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
from PIL import Image, ImageDraw, ImageFont
from io import BytesIO
import os
from marketplace.models import Product


class Command(BaseCommand):
    help = 'Generate product images for all products'

    def handle(self, *args, **options):
        # Product colors for visual variety
        colors = {
            'Wireless Headphones': '#FF6B6B',
            'USB-C Cable': '#4ECDC4',
            'Phone Stand': '#45B7D1',
            'Portable Power Bank': '#FFA07A',
            'Mechanical Keyboard': '#98D8C8',
            'Wireless Mouse': '#F7DC6F',
            'Laptop Cooling Pad': '#BB8FCE',
            'HDMI Cable': '#85C1E2',
            'USB Hub': '#F8B88B',
            'Screen Protector': '#A9DFBF',
            'Desk Lamp': '#F9E79F',
            'Webcam HD': '#D7BDE2',
        }

        products = Product.objects.all()

        for product in products:
            if not product.image:
                try:
                    # Create image
                    img = Image.new('RGB', (400, 400), color=colors.get(product.title, '#3498DB'))
                    draw = ImageDraw.Draw(img)

                    # Try to use a nice font, fall back to default if not available
                    try:
                        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 40)
                    except:
                        font = ImageFont.load_default()

                    # Add product emoji or icon
                    icons = {
                        'Wireless Headphones': '🎧',
                        'USB-C Cable': '🔌',
                        'Phone Stand': '📱',
                        'Portable Power Bank': '🔋',
                        'Mechanical Keyboard': '⌨️',
                        'Wireless Mouse': '🖱️',
                        'Laptop Cooling Pad': '❄️',
                        'HDMI Cable': '📺',
                        'USB Hub': '🔗',
                        'Screen Protector': '🛡️',
                        'Desk Lamp': '💡',
                        'Webcam HD': '📷',
                    }

                    icon = icons.get(product.title, '📦')

                    # Draw emoji/icon
                    draw.text((50, 80), icon, fill='white', font=font)

                    # Draw product name
                    text = product.title
                    try:
                        small_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 28)
                    except:
                        small_font = font

                    draw.text((50, 250), text, fill='white', font=small_font)

                    # Save to buffer
                    buffer = BytesIO()
                    img.save(buffer, format='PNG')
                    buffer.seek(0)

                    # Save to product
                    image_name = f'products/{product.title.lower().replace(" ", "_")}.png'
                    product.image.save(image_name, ContentFile(buffer.read()), save=True)

                    self.stdout.write(
                        self.style.SUCCESS(f'✓ Generated image for: {product.title}')
                    )
                except Exception as e:
                    self.stdout.write(
                        self.style.ERROR(f'✗ Failed to generate image for {product.title}: {str(e)}')
                    )
            else:
                self.stdout.write(
                    self.style.WARNING(f'• Image already exists: {product.title}')
                )

        self.stdout.write(
            self.style.SUCCESS('\n✅ Successfully generated product images!')
        )
