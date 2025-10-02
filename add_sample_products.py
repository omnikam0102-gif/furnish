#!/usr/bin/env python
"""
Script to add sample products to the HavenHome furniture store
"""
import os
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'furnish.settings')
django.setup()

from store.models import Product

def create_sample_products():
    """Create sample furniture products"""
    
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
            'description': 'Low-profile coffee table with clean lines and natural wood grain. Perfect centerpiece for any living room.',
            'price': 199.99,
            'category': 'Table',
            'stock': 20
        },
        {
            'name': 'Ergonomic Office Chair',
            'description': 'Professional office chair with lumbar support and adjustable height. Ideal for home offices.',
            'price': 249.99,
            'category': 'Chair',
            'stock': 18
        },
        {
            'name': 'Wooden Bookshelf',
            'description': '5-tier bookshelf with ample storage space. Made from sustainable wood materials.',
            'price': 159.99,
            'category': 'Storage',
            'stock': 14
        },
        {
            'name': 'Luxury King Bed',
            'description': 'Premium king-size bed with upholstered headboard and built-in nightstands.',
            'price': 1299.99,
            'category': 'Bed',
            'stock': 6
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
            print(f"✓ Created: {product.name} - ${product.price}")
        else:
            print(f"- Exists: {product.name} - ${product.price}")
    
    print(f"\n🎉 Successfully created {created_count} new products!")
    print(f"📊 Total products in database: {Product.objects.count()}")

if __name__ == '__main__':
    create_sample_products()