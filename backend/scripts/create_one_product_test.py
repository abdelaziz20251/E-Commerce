import os
import sys
# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
import django
django.setup()

from products.models import Product
from django.contrib.auth import get_user_model
User = get_user_model()

seller = User.objects.filter(role='seller').first() or User.objects.first()
if not seller:
    print('No user found. Create a user and rerun.')
    sys.exit(1)

p = Product(name='AutoSKU Test', description='Test', price=9.99, stock=5, seller=seller)
p.save()
print('Created product:', p.id, p.sku)
