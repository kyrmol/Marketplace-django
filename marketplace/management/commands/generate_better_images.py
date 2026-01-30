from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
from PIL import Image, ImageDraw, ImageFont
from io import BytesIO
import os
from marketplace.models import Product


class Command(BaseCommand):
    help = 'Generate better product images'

    def handle(self, *args, **options):
        products_config = {
            'Wireless Headphones': {
                'color1': '#1a1a1a',
                'color2': '#2d2d2d',
                'icon': '🎧',
                'accent': '#ffffff'
            },
            'USB-C Cable': {
                'color1': '#2c3e50',
                'color2': '#34495e',
                'icon': '⚡',
                'accent': '#3498db'
            },
            'Phone Stand': {
                'color1': '#16a085',
                'color2': '#1abc9c',
                'icon': '📱',
                'accent': '#ffffff'
            },
            'Portable Power Bank': {
                'color1': '#27ae60',
                'color2': '#2ecc71',
                'icon': '🔋',
                'accent': '#ffffff'
            },
            'Mechanical Keyboard': {
                'color1': '#8e44ad',
                'color2': '#9b59b6',
                'icon': '⌨',
                'accent': '#ffffff'
            },
            'Wireless Mouse': {
                'color1': '#2980b9',
                'color2': '#3498db',
                'icon': '🖱',
                'accent': '#ffffff'
            },
            'Laptop Cooling Pad': {
                'color1': '#16a085',
                'color2': '#48c9b0',
                'icon': '❄',
                'accent': '#ffffff'
            },
            'HDMI Cable': {
                'color1': '#c0392b',
                'color2': '#e74c3c',
                'icon': '📺',
                'accent': '#ffffff'
            },
            'USB Hub': {
                'color1': '#d35400',
                'color2': '#e67e22',
                'icon': '🔌',
                'accent': '#ffffff'
            },
            'Screen Protector': {
                'color1': '#7f8c8d',
                'color2': '#95a5a6',
                'icon': '🛡',
                'accent': '#ffffff'
            },
            'Desk Lamp': {
                'color1': '#f39c12',
                'color2': '#f1c40f',
                'icon': '💡',
                'accent': '#2c3e50'
            },
            'Webcam HD': {
                'color1': '#8e44ad',
                'color2': '#a569bd',
                'icon': '📷',
                'accent': '#ffffff'
            },
        }

        products = Product.objects.all()

        for product in products:
            config = products_config.get(product.title, {
                'color1': '#34495e',
                'color2': '#2c3e50',
                'icon': '📦',
                'accent': '#ffffff'
            })

            try:
                # Create larger, higher quality image
                width, height = 800, 800
                img = Image.new('RGB', (width, height), color='white')
                draw = ImageDraw.Draw(img)

                # Create gradient background
                for i in range(height):
                    # Calculate gradient
                    ratio = i / height
                    # Simple interpolation between two colors
                    r1, g1, b1 = self.hex_to_rgb(config['color1'])
                    r2, g2, b2 = self.hex_to_rgb(config['color2'])

                    r = int(r1 + (r2 - r1) * ratio)
                    g = int(g1 + (g2 - g1) * ratio)
                    b = int(b1 + (b2 - b1) * ratio)

                    draw.rectangle([(0, i), (width, i + 1)], fill=(r, g, b))

                # Add subtle grid pattern
                grid_color = self.adjust_brightness(config['color2'], 0.9)
                for x in range(0, width, 100):
                    draw.line([(x, 0), (x, height)], fill=grid_color, width=1)
                for y in range(0, height, 100):
                    draw.line([(0, y), (width, y)], fill=grid_color, width=1)

                # Load fonts
                try:
                    icon_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 180)
                    title_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 48)
                    price_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 72)
                except:
                    icon_font = ImageFont.load_default()
                    title_font = ImageFont.load_default()
                    price_font = ImageFont.load_default()

                # Draw icon
                icon = config['icon']
                icon_bbox = draw.textbbox((0, 0), icon, font=icon_font)
                icon_width = icon_bbox[2] - icon_bbox[0]
                icon_height = icon_bbox[3] - icon_bbox[1]
                icon_x = (width - icon_width) // 2
                icon_y = 150

                # Draw icon shadow
                shadow_offset = 5
                draw.text((icon_x + shadow_offset, icon_y + shadow_offset), icon,
                         fill=(0, 0, 0, 128), font=icon_font)
                draw.text((icon_x, icon_y), icon, fill=config['accent'], font=icon_font)

                # Draw product title
                # Split title into words for better layout
                words = product.title.split()
                if len(words) > 2:
                    line1 = ' '.join(words[:len(words)//2])
                    line2 = ' '.join(words[len(words)//2:])

                    bbox1 = draw.textbbox((0, 0), line1, font=title_font)
                    w1 = bbox1[2] - bbox1[0]
                    x1 = (width - w1) // 2

                    bbox2 = draw.textbbox((0, 0), line2, font=title_font)
                    w2 = bbox2[2] - bbox2[0]
                    x2 = (width - w2) // 2

                    draw.text((x1, 450), line1, fill=config['accent'], font=title_font)
                    draw.text((x2, 510), line2, fill=config['accent'], font=title_font)
                else:
                    title_bbox = draw.textbbox((0, 0), product.title, font=title_font)
                    title_width = title_bbox[2] - title_bbox[0]
                    title_x = (width - title_width) // 2
                    draw.text((title_x, 480), product.title, fill=config['accent'], font=title_font)

                # Draw price
                price_text = f"${product.price}"
                price_bbox = draw.textbbox((0, 0), price_text, font=price_font)
                price_width = price_bbox[2] - price_bbox[0]
                price_x = (width - price_width) // 2

                # Draw price background
                padding = 20
                draw.rectangle([
                    (price_x - padding, 600 - padding),
                    (price_x + price_width + padding, 680 + padding)
                ], fill=(255, 255, 255, 200))

                draw.text((price_x, 600), price_text, fill=config['color1'], font=price_font)

                # Save to buffer
                buffer = BytesIO()
                img.save(buffer, format='PNG', quality=95)
                buffer.seek(0)

                # Save to product
                image_name = f'products/{product.title.lower().replace(" ", "_")}_v2.png'
                product.image.save(image_name, ContentFile(buffer.read()), save=True)

                self.stdout.write(
                    self.style.SUCCESS(f'✓ Generated image for: {product.title}')
                )
            except Exception as e:
                self.stdout.write(
                    self.style.ERROR(f'✗ Failed to generate image for {product.title}: {str(e)}')
                )

        self.stdout.write(
            self.style.SUCCESS('\n✅ Successfully generated product images!')
        )

    def hex_to_rgb(self, hex_color):
        """Convert hex color to RGB tuple"""
        hex_color = hex_color.lstrip('#')
        return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

    def adjust_brightness(self, hex_color, factor):
        """Adjust brightness of a hex color"""
        r, g, b = self.hex_to_rgb(hex_color)
        r = int(r * factor)
        g = int(g * factor)
        b = int(b * factor)
        return (r, g, b)
