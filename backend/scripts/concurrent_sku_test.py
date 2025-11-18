import os
import sys
import threading
import random
import time
import traceback

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
import django
django.setup()

from products.models import Product
from django.contrib.auth import get_user_model

User = get_user_model()

# Pick an existing seller (or any user) to assign as seller
seller = User.objects.filter(role='seller').first() or User.objects.first()
if not seller:
    print("No user found in DB. Create a user (preferably with role='seller') and retry.")
    sys.exit(1)

# Monkeypatch Product.generate_sku to a small space to increase collision likelihood
choices = ['AA', 'AB', 'AC', 'AD', 'AE']

def small_sku():
    from datetime import datetime
    date_str = datetime.now().strftime('%Y%m%d')
    rand = random.choice(choices)
    return f"PRD-{date_str}-{rand}"

Product.generate_sku = staticmethod(small_sku)

results = []
lock = threading.Lock()


def create_product(i):
    try:
        p = Product.objects.create(
            name=f"Concurrent {i}",
            description="Concurrency test",
            price=1.00,
            stock=1,
            seller=seller,
        )
        with lock:
            results.append((i, 'created', p.sku))
    except Exception as e:
        with lock:
            results.append((i, 'error', repr(e)))


if __name__ == '__main__':
    n = 50
    threads = []
    for i in range(n):
        t = threading.Thread(target=create_product, args=(i,))
        threads.append(t)

    start = time.time()
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    elapsed = time.time() - start

    created = [r for r in results if r[1] == 'created']
    errors = [r for r in results if r[1] == 'error']

    print(f"Total attempted: {n}, created: {len(created)}, errors: {len(errors)} (elapsed: {elapsed:.2f}s)")
    if created:
        print("Sample created SKUs:")
        for c in created[:10]:
            print(c)
    if errors:
        print("Sample errors:")
        for e in errors[:10]:
            print(e)

    # Print totals per SKU to see duplicates
    from collections import Counter
    skus = [c[2] for c in created]
    print('SKU counts:', Counter(skus))
