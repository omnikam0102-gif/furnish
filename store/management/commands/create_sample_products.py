from django.core.management.base import BaseCommand
from store.models import Product

class Command(BaseCommand):
    help = 'Create sample products for the HavenHome furniture store'
    
    def handle(self, *args, **options):
        products = [
            {
                'name': 'Modern Blue Sofa',
                'description': 'Comfortable 3-seater sofa with premium fabric upholstery and wooden legs. Perfect for modern living rooms.',
                'price': 899.99,
                'category': 'Sofa',
                'stock': 15
            },
            {
                'name': 'Elegant Armchair',
                'description': 'Stylish single-seat armchair with ergonomic design and soft cushioning. Great for reading corners.',
                'price': 299.99,
                'category': 'Chair',
                'stock': 25
            },
            {
                'name': 'Oak Dining Table',
                'description': 'Solid oak dining table that seats 6 people. Durable construction with natural wood finish.',
                'price': 699.99,
                'category': 'Table',
                'stock': 8
            },
            {
                'name': 'Minimalist Bed Frame',
                'description': 'Clean-lined bed frame in queen size with wooden slats. No box spring required.',
                'price': 449.99,
                'category': 'Bed',
                'stock': 12
            },
            {
                'name': 'Scandinavian Coffee Table',
                'description': 'Low-profile coffee table with clean lines and natural wood grain.',
                'price': 199.99,
                'category': 'Table',
                'stock': 20
            },
            {
                'name': 'Ergonomic Office Chair',
                'description': 'Professional office chair with lumbar support and adjustable height.',
                'price': 249.99,
                'category': 'Chair',
                'stock': 18
            }
        ]
        
        created_count = 0
        for product_data in products:
            product, created = Product.objects.get_or_create(
                name=product_data['name'],
                defaults=product_data
            )
            
            if created:
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'✓ Created: {product.name} - ${product.price}')
                )
            else:
                self.stdout.write(f'- Exists: {product.name}')
        
        self.stdout.write(
            self.style.SUCCESS(f'\n🎉 Successfully created {created_count} new products!')
        )
        self.stdout.write(f'📊 Total products: {Product.objects.count()}')