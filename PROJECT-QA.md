# ❓ Koshk E-Commerce Platform - Complete Q&A Guide

## 📖 Document Purpose
Comprehensive question and answer guide covering every aspect of the project. Each answer includes file references showing where the relevant code is located.

---

## 📋 Table of Contents
1. [General Questions](#general-questions)
2. [Setup & Installation](#setup--installation)
3. [Authentication & Users](#authentication--users)
4. [Products & Categories](#products--categories)
5. [Shopping Cart](#shopping-cart)
6. [Checkout & Orders](#checkout--orders)
7. [Seller System](#seller-system)
8. [Reviews & Ratings](#reviews--ratings)
9. [Database & Models](#database--models)
10. [API Endpoints](#api-endpoints)
11. [Frontend & State Management](#frontend--state-management)
12. [Security & Permissions](#security--permissions)
13. [File Uploads & Media](#file-uploads--media)
14. [Error Handling](#error-handling)
15. [Performance & Optimization](#performance--optimization)
16. [Troubleshooting](#troubleshooting)
17. [Deployment](#deployment)

---

## 🎯 General Questions

### Q: What is this project?
**A:** This is a full-stack e-commerce platform similar to Amazon/eBay. It allows users to browse products, add them to cart, checkout, and make purchases. Sellers can register, add products, and manage orders. The platform includes features like reviews, ratings, wishlist, order tracking, and seller analytics.

**Files:**
- Overview: `PROJECT-STRUCTURE.md`
- Architecture: `FEATURE-GUIDE.md`

---

### Q: What technologies are used?
**A:** 
- **Backend**: Django 4.x with Django REST Framework, SQLite database, JWT authentication
- **Frontend**: Next.js 14 (App Router), React 18, Tailwind CSS, Zustand state management
- **API Communication**: Axios with interceptors
- **File Storage**: Local media storage (configurable for S3/CDN)

**Files:**
- Backend dependencies: `koshk-byHany/backend/requirements.txt`
- Frontend dependencies: `koshk-byHany/frontend/package.json`
- Django settings: `koshk-byHany/backend/config/settings.py`
- Next.js config: `koshk-byHany/frontend/next.config.js`

---

### Q: How is the project structured?
**A:** Monorepo structure with separate backend and frontend directories:
```
koshk-byHany/
├── backend/     (Django REST API)
│   ├── config/       (Project settings)
│   ├── users/        (Authentication)
│   ├── sellers/      (Seller management)
│   ├── products/     (Product catalog)
│   ├── orders/       (Cart & Orders)
│   └── analytics/    (Business analytics)
└── frontend/    (Next.js app)
    ├── app/          (Pages & routes)
    ├── components/   (Reusable UI)
    ├── store/        (State management)
    └── services/     (API layer)
```

**Files:**
- Complete structure: `PROJECT-STRUCTURE.md`

---

### Q: What are the main features?
**A:**
1. **User Features**: Registration, login, profile management, order history
2. **Product Features**: Browse, search, filter, detailed views, reviews
3. **Shopping Features**: Cart, wishlist, guest checkout, order tracking
4. **Seller Features**: Product CRUD, order management, analytics dashboard
5. **Admin Features**: Django admin panel, user/product moderation

**Files:**
- Feature details: `FEATURE-GUIDE.md`

---

## 🚀 Setup & Installation

### Q: How do I set up the backend?
**A:** 
1. Navigate to backend directory
2. Create virtual environment: `python -m venv venv`
3. Activate: `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (Linux/Mac)
4. Install dependencies: `pip install -r requirements.txt`
5. Run migrations: `python manage.py migrate`
6. Create superuser: `python manage.py createsuperuser`
7. Run server: `python manage.py runserver`

**Files:**
- Requirements: `koshk-byHany/backend/requirements.txt`
- Manage script: `koshk-byHany/backend/manage.py`
- Settings: `koshk-byHany/backend/config/settings.py`

---

### Q: How do I set up the frontend?
**A:**
1. Navigate to frontend directory
2. Install dependencies: `npm install`
3. Create `.env.local` file with: `NEXT_PUBLIC_API_URL=http://localhost:8000/api`
4. Run development server: `npm run dev`
5. Access at: `http://localhost:3000`

**Files:**
- Package.json: `koshk-byHany/frontend/package.json`
- Environment example: `koshk-byHany/frontend/.env.example`
- Next config: `koshk-byHany/frontend/next.config.js`

---

### Q: What environment variables are needed?
**A:**

**Backend (.env):**
```
DEBUG=True
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///db.sqlite3
ALLOWED_HOSTS=localhost,127.0.0.1
CORS_ALLOWED_ORIGINS=http://localhost:3000
```

**Frontend (.env.local):**
```
NEXT_PUBLIC_API_URL=http://localhost:8000/api
```

**Files:**
- Backend env example: `koshk-byHany/backend/.env.example`
- Frontend env example: `koshk-byHany/frontend/.env.example`
- Settings reading env: `koshk-byHany/backend/config/settings.py` (lines 12-20)

---

### Q: How do I seed demo data?
**A:** Django management commands are available:

```bash
# Create demo users and sellers
python manage.py setup_local

# Create categories
python manage.py seed_categories

# Create demo products
python manage.py seed_products

# Create demo orders
python manage.py seed_orders
```

**Files:**
- Setup local: `koshk-byHany/backend/users/management/commands/setup_local.py`
- Seed categories: `koshk-byHany/backend/products/management/commands/seed_categories.py`
- Seed products: `koshk-byHany/backend/products/management/commands/seed_products.py`
- Seed orders: `koshk-byHany/backend/orders/management/commands/seed_orders.py`

---

## 🔐 Authentication & Users

### Q: How does user registration work?
**A:** User registers with email, password, name, and phone. Backend validates email uniqueness, hashes password using PBKDF2, and creates User record. No automatic login - user must log in after registration.

**API Flow:**
```
POST /api/users/register/
Body: { email, password, first_name, last_name, phone_number }
Response: { user_data } (no token)
```

**Files:**
- Backend view: `koshk-byHany/backend/users/views.py` (RegisterView class)
- Serializer: `koshk-byHany/backend/users/serializers.py` (RegisterSerializer)
- User model: `koshk-byHany/backend/users/models.py` (User class)
- Frontend page: `koshk-byHany/frontend/app/register/page.js`

---

### Q: How does login/authentication work?
**A:** Uses JWT (JSON Web Tokens). User submits email/password, backend validates and returns access token (60 min expiry) and refresh token (7 days). Frontend stores tokens in localStorage and includes access token in all subsequent requests.

**API Flow:**
```
POST /api/users/login/
Body: { email, password }
Response: { access, refresh, user }
```

**Files:**
- Backend view: `koshk-byHany/backend/users/views.py` (LoginView class)
- JWT settings: `koshk-byHany/backend/config/settings.py` (lines 150-160, SIMPLE_JWT config)
- Auth store: `koshk-byHany/frontend/store/useAuthStore.js`
- Axios interceptor: `koshk-byHany/frontend/services/api.js` (lines 15-50)
- Login page: `koshk-byHany/frontend/app/login/page.js`

---

### Q: How does token refresh work?
**A:** When access token expires (401 error), frontend automatically sends refresh token to get new access token. If refresh token is also expired, user must log in again.

**API Flow:**
```
POST /api/users/token/refresh/
Body: { refresh: "token_here" }
Response: { access: "new_token" }
```

**Files:**
- Refresh interceptor: `koshk-byHany/frontend/services/api.js` (lines 35-65)
- Backend endpoint: Django REST Framework SimpleJWT handles this automatically

---

### Q: Where is user profile stored/updated?
**A:** User profile includes personal information (name, email, phone, address, etc.). Can be viewed and updated through profile endpoints.

**API Flow:**
```
GET /api/users/profile/     (view profile)
PUT /api/users/profile/     (update full profile)
PATCH /api/users/profile/   (partial update)
```

**Files:**
- Backend view: `koshk-byHany/backend/users/views.py` (ProfileView class)
- User model: `koshk-byHany/backend/users/models.py` (User class with all fields)
- Frontend page: `koshk-byHany/frontend/app/account/page.js`
- Profile completion: `koshk-byHany/frontend/app/profile/complete/page.js`

---

### Q: How do I change password?
**A:** User must provide old password and new password. Backend validates old password before setting new one.

**API Flow:**
```
POST /api/users/change-password/
Body: { old_password, new_password }
Response: { message: "Password changed successfully" }
```

**Files:**
- Backend view: `koshk-byHany/backend/users/views.py` (ChangePasswordView class)
- Implementation: Check authenticate() with old password, then set_password() with new

---

### Q: What user fields are available?
**A:** 
- **Basic**: email, password, first_name, last_name, phone_number
- **Profile**: address, city, country, postal_code, birthdate
- **System**: is_seller, is_staff, is_active, wallet_balance
- **Timestamps**: date_joined, last_login

**Files:**
- Model definition: `koshk-byHany/backend/users/models.py` (lines 10-50, User class)
- Migrations: `koshk-byHany/backend/users/migrations/`

---

## 📦 Products & Categories

### Q: How do I create a product?
**A:** Only sellers can create products. Seller must be authenticated, submit product details (name, description, price, stock, category, image). Backend validates seller status and creates product linked to seller.

**API Flow:**
```
POST /api/products/
Headers: Authorization: Bearer {token}
Body (multipart/form-data): {
  name, description, price, stock_quantity,
  category, image (file)
}
Response: { product_data with id and slug }
```

**Files:**
- Backend view: `koshk-byHany/backend/products/views.py` (ProductViewSet.create)
- Product model: `koshk-byHany/backend/products/models.py` (Product class)
- Serializer: `koshk-byHany/backend/products/serializers.py` (ProductSerializer)
- Frontend page: `koshk-byHany/frontend/app/seller/products/add/page.js`

---

### Q: How are product slugs generated?
**A:** Slugs are auto-generated from product name using `slugify()`. If slug already exists, a random string is appended to make it unique.

**Files:**
- Slug generation: `koshk-byHany/backend/products/models.py` (Product.save() method, lines 40-50)
- Uses Django's `slugify()` utility and `uuid` for uniqueness

---

### Q: How do I update/delete a product?
**A:** Only the seller who created the product can update/delete it. Backend checks `product.seller == request.user.seller_profile`.

**API Flow:**
```
PUT /api/products/{slug}/      (full update)
PATCH /api/products/{slug}/    (partial update)
DELETE /api/products/{slug}/   (delete)
```

**Files:**
- Backend view: `koshk-byHany/backend/products/views.py` (ProductViewSet.update, destroy)
- Permission check: Same file, checks ownership
- Frontend edit page: `koshk-byHany/frontend/app/seller/products/edit/[slug]/page.js`
- Frontend list: `koshk-byHany/frontend/app/seller/products/page.js`

---

### Q: How does product search and filtering work?
**A:** Products can be filtered by category, price range, search term (name/description), and sorted by various fields.

**API Flow:**
```
GET /api/products/?category=electronics&min_price=50&max_price=500&search=wireless&ordering=-created_at
```

**Files:**
- Backend view: `koshk-byHany/backend/products/views.py` (ProductViewSet with filter_backends)
- Filter implementation: Uses DRF's SearchFilter, OrderingFilter
- Frontend implementation: `koshk-byHany/frontend/app/products/page.js` (filter state and API calls)

---

### Q: How are categories managed?
**A:** Categories are predefined (Electronics, Fashion, Home & Garden, etc.). Can be seeded using management command or created via admin panel.

**API Flow:**
```
GET /api/products/categories/  (list all categories)
```

**Files:**
- Category model: `koshk-byHany/backend/products/models.py` (Category class)
- Seed command: `koshk-byHany/backend/products/management/commands/seed_categories.py`
- Backend view: `koshk-byHany/backend/products/views.py` (CategoryListView)
- Frontend usage: `koshk-byHany/frontend/app/seller/products/add/page.js` (category dropdown)

---

### Q: How is product stock managed?
**A:** Stock is tracked in `Product.stock_quantity`. When order is placed, stock is reduced. Checkout validates sufficient stock before creating order.

**Files:**
- Product model: `koshk-byHany/backend/products/models.py` (stock_quantity field)
- Stock validation: `koshk-byHany/backend/orders/views.py` (CheckoutView, stock check logic)
- Stock reduction: Same file, reduces stock when order is created
- Frontend display: `koshk-byHany/frontend/app/products/[slug]/page.js` (shows stock status)

---

### Q: What happens when product is out of stock?
**A:** Product can still be viewed but "Add to Cart" is disabled. If user tries to add via API, backend returns 400 error with "Insufficient stock" message.

**Files:**
- Backend validation: `koshk-byHany/backend/orders/views.py` (CartViewSet.add_to_cart, stock check)
- Frontend UI: `koshk-byHany/frontend/app/products/[slug]/page.js` (disabled button when stock === 0)

---

## 🛒 Shopping Cart

### Q: How does the shopping cart work?
**A:** Each authenticated user has one cart. Cart persists in database and contains multiple CartItems (product + quantity). Guest users can also have carts using guest_token.

**Database Structure:**
```
Cart (one per user)
└── CartItems (multiple)
    ├── product (FK to Product)
    ├── quantity
    └── price (snapshot at addition time)
```

**Files:**
- Cart model: `koshk-byHany/backend/orders/models.py` (Cart and CartItem classes)
- Backend view: `koshk-byHany/backend/orders/views.py` (CartViewSet)
- Frontend state: `koshk-byHany/frontend/store/useCartStore.js`
- Frontend page: `koshk-byHany/frontend/app/cart/page.js`

---

### Q: How do I add items to cart?
**A:** User clicks "Add to Cart" on product page. Frontend sends product_id and quantity to backend. Backend creates/updates CartItem and returns updated cart.

**API Flow:**
```
POST /api/cart/add/
Body: { product_id: 42, quantity: 2 }
Response: { cart with all items }
```

**Files:**
- Backend view: `koshk-byHany/backend/orders/views.py` (CartViewSet.add_to_cart method)
- Frontend action: `koshk-byHany/frontend/store/useCartStore.js` (addToCart function)
- UI trigger: `koshk-byHany/frontend/app/products/[slug]/page.js` (Add to Cart button)

---

### Q: How do I update cart item quantity?
**A:** User changes quantity in cart page. Frontend sends new quantity to backend. Backend validates stock and updates CartItem.

**API Flow:**
```
PUT /api/cart/update/{cart_item_id}/
Body: { quantity: 5 }
Response: { updated cart_item }
```

**Files:**
- Backend view: `koshk-byHany/backend/orders/views.py` (CartViewSet.update_quantity)
- Frontend action: `koshk-byHany/frontend/store/useCartStore.js` (updateQuantity function)
- UI component: `koshk-byHany/frontend/components/CartItem.js` (quantity controls)

---

### Q: How do I remove items from cart?
**A:** User clicks remove button. Frontend sends delete request. Backend deletes CartItem.

**API Flow:**
```
DELETE /api/cart/remove/{cart_item_id}/
Response: { message: "Item removed" }
```

**Files:**
- Backend view: `koshk-byHany/backend/orders/views.py` (CartViewSet.remove_item)
- Frontend action: `koshk-byHany/frontend/store/useCartStore.js` (removeItem function)
- UI component: `koshk-byHany/frontend/components/CartItem.js` (remove button)

---

### Q: Can guest users have a cart?
**A:** Yes. Cart is created with a guest_token (UUID) instead of user_id. Token is stored in localStorage. When guest registers/logs in, cart can be merged.

**Files:**
- Guest cart logic: `koshk-byHany/backend/orders/models.py` (Cart model with guest_token field)
- Cart model migration: `koshk-byHany/backend/orders/migrations/0004_cart_guest_token_order_guest_email_alter_cart_user_and_more.py`

---

### Q: How is cart synced between frontend and backend?
**A:** Frontend uses Zustand for local state. Every cart operation (add/update/remove) calls backend API and syncs local state with response.

**Sync Flow:**
```
1. User action (e.g., add to cart)
2. Optimistically update local state (immediate UI feedback)
3. Send API request to backend
4. On success: sync local state with backend response
5. On error: rollback local state, show error
```

**Files:**
- State management: `koshk-byHany/frontend/store/useCartStore.js` (all cart operations)
- API calls: `koshk-byHany/frontend/services/api.js` (axios instance)

---

### Q: How is cart total calculated?
**A:** Frontend calculates total from local state. Backend also calculates to validate during checkout. Total = sum of (item.price × item.quantity) for all items.

**Files:**
- Frontend calculation: `koshk-byHany/frontend/store/useCartStore.js` (computed values)
- Backend calculation: `koshk-byHany/backend/orders/serializers.py` (CartSerializer with get_total_price method)
- Display: `koshk-byHany/frontend/app/cart/page.js` (shows cart total)

---

## 💳 Checkout & Orders

### Q: How does the checkout process work?
**A:** Multi-step process:
1. **Shipping**: User enters delivery address
2. **Payment**: User selects payment method (cash/card/wallet)
3. **Review**: User reviews order
4. **Confirm**: Backend creates order, reduces stock, clears cart

**API Flow:**
```
POST /api/orders/checkout/
Body: {
  shipping_address: { address, city, country, postal_code, phone },
  payment_method: "card",
  payment_details: { ... }
}
Response: { order_id, status, total_amount, ... }
```

**Files:**
- Backend view: `koshk-byHany/backend/orders/views.py` (CheckoutView class)
- Order model: `koshk-byHany/backend/orders/models.py` (Order and OrderItem classes)
- Frontend page: `koshk-byHany/frontend/app/checkout/page.js` (multi-step form)
- Checkout serializer: `koshk-byHany/backend/orders/serializers.py` (CheckoutSerializer)

---

### Q: What validations happen during checkout?
**A:**
1. Cart must not be empty
2. All products must still exist
3. Stock must be sufficient for all items
4. Payment details must be valid
5. Shipping address must be complete

**Files:**
- Validation logic: `koshk-byHany/backend/orders/views.py` (CheckoutView.post method)
- Serializer validation: `koshk-byHany/backend/orders/serializers.py` (CheckoutSerializer.validate)

---

### Q: How are orders stored?
**A:** Order table stores order-level info (user, total, status, shipping, payment). OrderItem table stores individual products purchased (product, quantity, price snapshot).

**Database Structure:**
```
Order
├── id (PK)
├── user (FK to User, nullable for guests)
├── guest_email (for guest orders)
├── status (Pending/Processing/Shipped/Delivered/Cancelled)
├── total_amount
├── shipping_address (JSON)
├── payment_method
└── OrderItems
    ├── product (FK)
    ├── seller (FK)
    ├── quantity
    ├── price_at_purchase (snapshot)
    └── is_refunded
```

**Files:**
- Models: `koshk-byHany/backend/orders/models.py` (Order and OrderItem classes)
- Migrations: `koshk-byHany/backend/orders/migrations/`

---

### Q: How do I view my orders?
**A:** Authenticated users can view all their orders. Each order shows items, status, shipping info, and total.

**API Flow:**
```
GET /api/orders/          (list all user's orders)
GET /api/orders/{id}/     (single order detail)
```

**Files:**
- Backend view: `koshk-byHany/backend/orders/views.py` (OrderViewSet)
- Serializer: `koshk-byHany/backend/orders/serializers.py` (OrderSerializer)
- Frontend list: `koshk-byHany/frontend/app/orders/page.js`
- Frontend detail: `koshk-byHany/frontend/app/orders/[id]/page.js`

---

### Q: How do order statuses work?
**A:** Orders progress through statuses:
- **Pending**: Just created, awaiting processing
- **Processing**: Seller is preparing order
- **Shipped**: Order has been shipped
- **Delivered**: Order received by customer
- **Cancelled**: Order was cancelled

**Files:**
- Status choices: `koshk-byHany/backend/orders/models.py` (Order.STATUS_CHOICES)
- Status update: Seller can update in seller dashboard
- Seller view: `koshk-byHany/backend/orders/views.py` (OrderViewSet.update)
- Seller frontend: `koshk-byHany/frontend/app/seller/orders/[id]/page.js`

---

### Q: Can orders be cancelled?
**A:** Yes, users can cancel orders if status is "Pending" or "Processing". Once shipped, cannot be cancelled (only refunded).

**API Flow:**
```
POST /api/orders/{id}/cancel/
Response: { order with status="Cancelled" }
```

**Files:**
- Backend method: `koshk-byHany/backend/orders/views.py` (OrderViewSet.cancel - custom action)
- Status check: Only allows cancel if status in ['Pending', 'Processing']

---

### Q: How do refunds work?
**A:** Individual order items can be refunded. User requests refund, seller approves. Refunded items marked with `is_refunded=True` and `refunded_at` timestamp.

**API Flow:**
```
POST /api/orders/items/{order_item_id}/refund/
Body: { reason: "Product damaged" }
Response: { order_item with is_refunded=True }
```

**Files:**
- Backend view: `koshk-byHany/backend/orders/views.py` (refund action)
- Model fields: `koshk-byHany/backend/orders/models.py` (OrderItem.is_refunded, refunded_at)
- Migration: `koshk-byHany/backend/orders/migrations/0003_orderitem_is_refunded_orderitem_refunded_at_and_more.py`

---

### Q: Can guest users checkout?
**A:** Yes. Guest provides email during checkout. Order is created with guest_email instead of user. Confirmation sent to that email.

**Files:**
- Guest checkout logic: `koshk-byHany/backend/orders/views.py` (CheckoutView handles both authenticated and guest)
- Model support: `koshk-byHany/backend/orders/models.py` (Order.guest_email field)
- Frontend: `koshk-byHany/frontend/app/checkout/page.js` (email field for guests)

---

## 🏪 Seller System

### Q: How do I become a seller?
**A:** Authenticated user visits seller registration page, fills business information (business name, tax ID, bank details). Backend creates SellerProfile linked to user and sets `user.is_seller = True`.

**API Flow:**
```
POST /api/sellers/register/
Body: {
  business_name, tax_id, business_address,
  bank_name, bank_account_number
}
Response: { seller_profile_data }
```

**Files:**
- Backend view: `koshk-byHany/backend/sellers/views.py` (SellerRegisterView)
- Seller model: `koshk-byHany/backend/sellers/models.py` (SellerProfile class)
- Serializer: `koshk-byHany/backend/sellers/serializers.py` (SellerProfileSerializer)
- Frontend page: `koshk-byHany/frontend/app/seller/setup/page.js`

---

### Q: What information does a seller profile contain?
**A:**
- **Business**: business_name, tax_id, business_address
- **Banking**: bank_name, bank_account_number, bank_address
- **System**: commission_rate (default 15%), is_verified, rating
- **Relations**: user (one-to-one), products (one-to-many)

**Files:**
- Model definition: `koshk-byHany/backend/sellers/models.py` (SellerProfile class with all fields)
- Migrations: `koshk-byHany/backend/sellers/migrations/`

---

### Q: How do sellers manage their products?
**A:** Sellers access seller dashboard at `/seller/products`. Can view all their products, add new, edit existing, delete products.

**Pages:**
- List products: `/seller/products`
- Add product: `/seller/products/add`
- Edit product: `/seller/products/edit/{slug}`

**Files:**
- Backend: Products filtered by `product.seller == request.user.seller_profile`
- List page: `koshk-byHany/frontend/app/seller/products/page.js`
- Add page: `koshk-byHany/frontend/app/seller/products/add/page.js`
- Edit page: `koshk-byHany/frontend/app/seller/products/edit/[slug]/page.js`

---

### Q: How do sellers view and fulfill orders?
**A:** Sellers see orders containing their products. Can update order status (Pending → Processing → Shipped → Delivered).

**API Flow:**
```
GET /api/sellers/orders/              (all orders with seller's products)
PATCH /api/orders/{id}/               (update order status)
Body: { status: "Shipped" }
```

**Files:**
- Backend view: `koshk-byHany/backend/sellers/views.py` (SellerOrdersView)
- Order filtering: Shows only orders containing seller's products
- Frontend list: `koshk-byHany/frontend/app/seller/orders/page.js`
- Frontend detail: `koshk-byHany/frontend/app/seller/orders/[id]/page.js`

---

### Q: What analytics do sellers see?
**A:** Seller dashboard shows:
- Total revenue
- Total orders
- Average order value
- Revenue by date (last 30 days chart)
- Top selling products
- Order status breakdown

**API Flow:**
```
GET /api/analytics/seller/{seller_id}/
Response: {
  total_revenue, total_orders, avg_order_value,
  revenue_by_date: [...],
  top_products: [...],
  order_status_counts: {...}
}
```

**Files:**
- Backend view: `koshk-byHany/backend/analytics/views.py` (SellerAnalyticsView)
- Analytics models: `koshk-byHany/backend/analytics/models.py`
- Frontend dashboard: `koshk-byHany/frontend/app/seller/dashboard/page.js`

---

### Q: Can a seller update their business information?
**A:** Yes. Sellers can update business name, address, banking details through seller account page.

**API Flow:**
```
GET /api/sellers/profile/     (view seller profile)
PUT /api/sellers/profile/     (update seller profile)
```

**Files:**
- Backend view: `koshk-byHany/backend/sellers/views.py` (SellerProfileView)
- Frontend page: `koshk-byHany/frontend/app/seller/account/page.js`

---

### Q: What is the seller commission system?
**A:** Each seller has a commission_rate (default 15%). When calculating seller revenue, platform takes this percentage. Example: $100 sale with 15% commission = $85 for seller, $15 for platform.

**Files:**
- Commission field: `koshk-byHany/backend/sellers/models.py` (SellerProfile.commission_rate)
- Analytics calculation: `koshk-byHany/backend/analytics/views.py` (applies commission in revenue calculations)

---

## ⭐ Reviews & Ratings

### Q: How does the review system work?
**A:** Users who purchased a product can leave one review (rating 1-5 + comment). Product's average rating is automatically calculated from all reviews.

**API Flow:**
```
POST /api/products/{slug}/reviews/
Body: { rating: 5, comment: "Great product!" }
Response: { review_data }
```

**Files:**
- Review model: `koshk-byHany/backend/products/models.py` (Review class)
- Backend view: `koshk-byHany/backend/products/views.py` (ReviewViewSet)
- Serializer: `koshk-byHany/backend/products/serializers.py` (ReviewSerializer)
- Frontend component: `koshk-byHany/frontend/components/ReviewSection.js`

---

### Q: Can users review any product?
**A:** No. Users can only review products they have purchased. Backend checks order history before allowing review submission.

**Files:**
- Purchase validation: `koshk-byHany/backend/products/views.py` (ReviewViewSet.create - checks user's orders)
- Logic: Queries OrderItem to see if user purchased this product

---

### Q: Can users leave multiple reviews for the same product?
**A:** No. Database constraint ensures unique combination of (user, product). One user = one review per product.

**Files:**
- Model constraint: `koshk-byHany/backend/products/models.py` (Review class with unique_together)
- Migration: `koshk-byHany/backend/products/migrations/` (adds unique constraint)

---

### Q: How is product rating calculated?
**A:** Average of all review ratings. When review is created/updated/deleted, Django signal automatically recalculates product's average_rating and review_count.

**Signal Flow:**
```
Review created/updated/deleted
    ↓
Signal triggered (post_save/post_delete)
    ↓
Calculate: AVG(rating) from all reviews
    ↓
Update Product.average_rating and Product.review_count
```

**Files:**
- Signal handler: `koshk-byHany/backend/products/signals.py` (update_product_rating function)
- Signal registration: `koshk-byHany/backend/products/apps.py` (imports signals in ready())
- Product fields: `koshk-byHany/backend/products/models.py` (average_rating, review_count)

---

### Q: How do I view product reviews?
**A:** Reviews are displayed on product detail page. Fetched separately from product data.

**API Flow:**
```
GET /api/products/{slug}/reviews/
Response: [ { id, user, rating, comment, created_at }, ... ]
```

**Files:**
- Backend view: `koshk-byHany/backend/products/views.py` (ReviewViewSet.list)
- Frontend component: `koshk-byHany/frontend/components/ReviewSection.js`
- Frontend page: `koshk-byHany/frontend/app/products/[slug]/page.js` (includes ReviewSection)

---

### Q: Can users edit/delete their reviews?
**A:** Yes. Users can update or delete their own reviews.

**API Flow:**
```
PUT /api/products/{slug}/reviews/{id}/      (update)
DELETE /api/products/{slug}/reviews/{id}/   (delete)
```

**Files:**
- Backend view: `koshk-byHany/backend/products/views.py` (ReviewViewSet.update, destroy)
- Permission: View checks `review.user == request.user`

---

## 💾 Database & Models

### Q: What database is used?
**A:** SQLite3 for development. Can be easily upgraded to PostgreSQL for production by changing DATABASE_URL in settings.

**Files:**
- Database file: `koshk-byHany/backend/db.sqlite3`
- Settings: `koshk-byHany/backend/config/settings.py` (DATABASES configuration)

---

### Q: What are the main database tables?
**A:**
- **users_user**: User accounts
- **sellers_sellerprofile**: Seller business info
- **products_category**: Product categories
- **products_product**: Product catalog
- **products_review**: Product reviews
- **products_wishlist**: User wishlists
- **products_wishlistitem**: Wishlist items
- **orders_cart**: Shopping carts
- **orders_cartitem**: Cart items
- **orders_order**: Orders
- **orders_orderitem**: Order line items
- **analytics_salesanalytics**: Sales data

**Files:**
- All models: `koshk-byHany/backend/{app}/models.py` files
- Migrations: `koshk-byHany/backend/{app}/migrations/` directories

---

### Q: How do database relationships work?
**A:**
```
User ─(1:1)→ SellerProfile ─(1:many)→ Product
  │                                      │
  ├─(1:1)→ Cart ─(1:many)→ CartItem ────┤
  │                                      │
  ├─(1:1)→ Wishlist ─(1:many)→ WishlistItem
  │                                      │
  ├─(1:many)→ Order ─(1:many)→ OrderItem ┤
  │                                      │
  └─(1:many)→ Review ────────────────────┘
```

**Files:**
- Relationship definitions: Each model's ForeignKey and OneToOneField declarations
- Example: `koshk-byHany/backend/products/models.py` (Product has FK to SellerProfile)

---

### Q: What are Django migrations?
**A:** Migration files track database schema changes. Each file represents a change (add table, add field, modify field, etc.). Applied in order to build/update database.

**Commands:**
```bash
python manage.py makemigrations  # Create migration files
python manage.py migrate         # Apply migrations to database
python manage.py showmigrations  # Show migration status
```

**Files:**
- Migration files: `koshk-byHany/backend/{app}/migrations/00XX_*.py`
- Example: `koshk-byHany/backend/users/migrations/0001_initial.py` (creates User table)

---

### Q: How do I reset the database?
**A:**
```bash
# Delete database
rm db.sqlite3

# Delete migration files (optional, keeps migration history)
# find . -path "*/migrations/*.py" -not -name "__init__.py" -delete

# Recreate database
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Seed data
python manage.py setup_local
```

**Files:**
- Database file: `koshk-byHany/backend/db.sqlite3`

---

### Q: How do I access Django admin panel?
**A:** 
1. Create superuser: `python manage.py createsuperuser`
2. Run server: `python manage.py runserver`
3. Access: `http://localhost:8000/admin`
4. Login with superuser credentials

**Files:**
- Admin config: Each app's `admin.py` file
- Example: `koshk-byHany/backend/products/admin.py` (registers Product, Category, Review)
- URL: `koshk-byHany/backend/config/urls.py` (admin route)

---

## 🔌 API Endpoints

### Q: What is the base API URL?
**A:** Development: `http://localhost:8000/api/`

**Files:**
- Backend config: `koshk-byHany/backend/config/urls.py` (all API routes)
- Frontend config: `koshk-byHany/frontend/.env.local` (NEXT_PUBLIC_API_URL)

---

### Q: What are all the user endpoints?
**A:**
```
POST   /api/users/register/          - Register new user
POST   /api/users/login/             - Login (get JWT tokens)
POST   /api/users/token/refresh/     - Refresh access token
GET    /api/users/profile/           - Get user profile
PUT    /api/users/profile/           - Update user profile
PATCH  /api/users/profile/           - Partial update profile
POST   /api/users/change-password/   - Change password
```

**Files:**
- URL config: `koshk-byHany/backend/users/urls.py`
- Views: `koshk-byHany/backend/users/views.py`

---

### Q: What are all the product endpoints?
**A:**
```
GET    /api/products/                      - List products (with filters)
POST   /api/products/                      - Create product (sellers only)
GET    /api/products/{slug}/               - Get product detail
PUT    /api/products/{slug}/               - Update product (owner only)
PATCH  /api/products/{slug}/               - Partial update
DELETE /api/products/{slug}/               - Delete product (owner only)
GET    /api/products/categories/           - List all categories
GET    /api/products/{slug}/reviews/       - List product reviews
POST   /api/products/{slug}/reviews/       - Create review
PUT    /api/products/{slug}/reviews/{id}/  - Update review
DELETE /api/products/{slug}/reviews/{id}/  - Delete review
```

**Files:**
- URL config: `koshk-byHany/backend/products/urls.py`
- Views: `koshk-byHany/backend/products/views.py`

---

### Q: What are all the cart/order endpoints?
**A:**
```
GET    /api/cart/                    - Get user's cart
POST   /api/cart/add/                - Add item to cart
PUT    /api/cart/update/{id}/        - Update cart item quantity
DELETE /api/cart/remove/{id}/        - Remove cart item
DELETE /api/cart/clear/              - Clear entire cart

POST   /api/orders/checkout/         - Process checkout, create order
GET    /api/orders/                  - List user's orders
GET    /api/orders/{id}/             - Get order detail
POST   /api/orders/{id}/cancel/      - Cancel order
POST   /api/orders/items/{id}/refund/ - Request refund for item
```

**Files:**
- URL config: `koshk-byHany/backend/orders/urls.py`
- Views: `koshk-byHany/backend/orders/views.py`

---

### Q: What are all the seller endpoints?
**A:**
```
POST   /api/sellers/register/         - Register as seller
GET    /api/sellers/profile/          - Get seller profile
PUT    /api/sellers/profile/          - Update seller profile
GET    /api/sellers/orders/           - List orders with seller's products
GET    /api/analytics/seller/{id}/    - Get seller analytics
```

**Files:**
- URL config: `koshk-byHany/backend/sellers/urls.py`
- Views: `koshk-byHany/backend/sellers/views.py`
- Analytics: `koshk-byHany/backend/analytics/views.py`

---

### Q: What are all the wishlist endpoints?
**A:**
```
GET    /api/products/wishlist/           - Get user's wishlist
POST   /api/products/wishlist/add/       - Add product to wishlist
DELETE /api/products/wishlist/remove/{id}/ - Remove from wishlist
```

**Files:**
- URL config: `koshk-byHany/backend/products/urls.py`
- Views: `koshk-byHany/backend/products/views.py` (WishlistViewSet)

---

### Q: How is API authentication handled?
**A:** Most endpoints require JWT token in Authorization header:
```
Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGc...
```

Public endpoints (no auth required):
- Product listing/detail
- Category listing
- User registration/login

**Files:**
- JWT config: `koshk-byHany/backend/config/settings.py` (REST_FRAMEWORK settings)
- Token injection: `koshk-byHany/frontend/services/api.js` (Axios interceptors)

---

## 🎨 Frontend & State Management

### Q: What is the frontend routing structure?
**A:** Next.js 14 App Router with file-based routing:
```
app/
├── page.js                    → /
├── login/page.js              → /login
├── register/page.js           → /register
├── products/
│   ├── page.js                → /products
│   └── [slug]/page.js         → /products/{slug}
├── cart/page.js               → /cart
├── checkout/page.js           → /checkout
├── orders/
│   ├── page.js                → /orders
│   └── [id]/page.js           → /orders/{id}
└── seller/
    ├── dashboard/page.js      → /seller/dashboard
    ├── products/page.js       → /seller/products
    └── orders/page.js         → /seller/orders
```

**Files:**
- All page files: `koshk-byHany/frontend/app/`

---

### Q: How does state management work?
**A:** Uses Zustand (lightweight alternative to Redux). Two main stores:
1. **Auth Store**: User authentication state (user, token, isAuthenticated)
2. **Cart Store**: Shopping cart state (items, operations)

**Files:**
- Auth store: `koshk-byHany/frontend/store/useAuthStore.js`
- Cart store: `koshk-byHany/frontend/store/useCartStore.js`
- Store initialization: `koshk-byHany/frontend/components/ClientLayout.js`

---

### Q: How do I use the auth store?
**A:**
```javascript
import { useAuthStore } from '@/store/useAuthStore';

function Component() {
  const { user, isAuthenticated, login, logout } = useAuthStore();
  
  if (!isAuthenticated) {
    return <div>Please login</div>;
  }
  
  return <div>Welcome, {user.first_name}!</div>;
}
```

**Files:**
- Store definition: `koshk-byHany/frontend/store/useAuthStore.js`
- Usage examples: Any page/component using authentication

---

### Q: How do I use the cart store?
**A:**
```javascript
import { useCartStore } from '@/store/useCartStore';

function Component() {
  const { items, totalItems, addToCart, removeItem } = useCartStore();
  
  return (
    <div>
      Cart Items: {totalItems}
      <button onClick={() => addToCart(product, 1)}>Add to Cart</button>
    </div>
  );
}
```

**Files:**
- Store definition: `koshk-byHany/frontend/store/useCartStore.js`
- Usage example: `koshk-byHany/frontend/app/products/[slug]/page.js`

---

### Q: How does API communication work?
**A:** Centralized Axios instance with interceptors for token management.

**Features:**
- Automatically adds Authorization header
- Handles token refresh on 401
- Centralized error handling
- Base URL configuration

**Files:**
- API service: `koshk-byHany/frontend/services/api.js`
- Configuration: Reads from NEXT_PUBLIC_API_URL environment variable

---

### Q: What reusable components are available?
**A:**
- **Navbar**: Main navigation (buyer view)
- **SellerNavbar**: Seller-specific navigation
- **ProductCard**: Display product in grid
- **CartItem**: Display item in cart with controls
- **ReviewSection**: Display and submit reviews
- **Toast**: Notification messages
- **SearchAutocomplete**: Search with suggestions
- **MegaMenu**: Category dropdown menu

**Files:**
- All components: `koshk-byHany/frontend/components/`

---

### Q: How is Tailwind CSS used?
**A:** Utility-first CSS framework. Classes applied directly in JSX.

**Configuration:**
- Custom colors, fonts, spacing
- Dark mode support (if configured)
- Responsive breakpoints

**Files:**
- Tailwind config: `koshk-byHany/frontend/tailwind.config.js`
- Global styles: `koshk-byHany/frontend/app/globals.css`
- PostCSS config: `koshk-byHany/frontend/postcss.config.js`

---

### Q: How do I add a new page?
**A:**
1. Create file in `app/` directory: `app/new-page/page.js`
2. Export default function component
3. Access at `/new-page`

**Example:**
```javascript
// app/new-page/page.js
export default function NewPage() {
  return <div>New Page Content</div>;
}
```

**Files:**
- App directory: `koshk-byHany/frontend/app/`
- Layout: `koshk-byHany/frontend/app/layout.js` (wraps all pages)

---

## 🔒 Security & Permissions

### Q: How are passwords stored?
**A:** Passwords are hashed using PBKDF2 algorithm with SHA256. Never stored in plain text. Django handles hashing automatically.

**Process:**
1. User submits password
2. Django generates random salt
3. Hashes password with salt (260,000 iterations)
4. Stores: `pbkdf2_sha256$iterations$salt$hash`

**Files:**
- Password hashing: Django built-in (django.contrib.auth)
- User model: `koshk-byHany/backend/users/models.py` (uses AbstractUser)
- Settings: `koshk-byHany/backend/config/settings.py` (PASSWORD_HASHERS)

---

### Q: How is JWT token security implemented?
**A:**
- **Access Token**: Short-lived (60 minutes)
- **Refresh Token**: Longer-lived (7 days)
- **Signing**: HMAC SHA256 with SECRET_KEY
- **Verification**: Signature checked on every request

**Files:**
- JWT settings: `koshk-byHany/backend/config/settings.py` (SIMPLE_JWT configuration)
- Token generation: Django REST Framework SimpleJWT library
- Token usage: `koshk-byHany/frontend/services/api.js` (token storage and injection)

---

### Q: What is CORS and how is it configured?
**A:** CORS (Cross-Origin Resource Sharing) allows frontend (localhost:3000) to make requests to backend (localhost:8000). Without CORS, browser blocks cross-origin requests.

**Configuration:**
```python
CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",  # Frontend
]
```

**Files:**
- Settings: `koshk-byHany/backend/config/settings.py` (CORS configuration)
- Middleware: django-cors-headers package
- Installed: `koshk-byHany/backend/requirements.txt` (django-cors-headers)

---

### Q: What permission classes are used?
**A:**
- **AllowAny**: Public access (product listing, registration)
- **IsAuthenticated**: Requires valid JWT token (cart, orders, profile)
- **IsAdminUser**: Requires staff/admin status
- **Custom**: IsOwner, IsSeller (custom permission classes)

**Example:**
```python
class CartViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated]  # Requires login
```

**Files:**
- DRF permissions: Django REST Framework built-in
- Custom permissions: Can be added in `permissions.py` files
- Usage: In view classes (permission_classes attribute)

---

### Q: How is CSRF protection handled?
**A:** CSRF protection is enabled for Django templates but disabled for API endpoints (uses JWT instead). API endpoints are protected by JWT authentication.

**Files:**
- Settings: `koshk-byHany/backend/config/settings.py` (CSRF_TRUSTED_ORIGINS)
- Middleware: django.middleware.csrf.CsrfViewMiddleware
- API exemption: DRF automatically handles CSRF for API views

---

### Q: How do you prevent SQL injection?
**A:** Django ORM automatically escapes all queries. Never use raw SQL without parameterization.

**Safe (ORM):**
```python
Product.objects.filter(name=user_input)  # Automatically escaped
```

**Unsafe (avoid):**
```python
Product.objects.raw(f"SELECT * FROM products WHERE name = '{user_input}'")
```

**Files:**
- All model queries: Use Django ORM throughout codebase
- Example: `koshk-byHany/backend/products/views.py` (all queries use ORM)

---

## 📁 File Uploads & Media

### Q: How are product images uploaded?
**A:** Product images are uploaded as multipart/form-data. Django saves to media/products/ directory.

**Upload Process:**
1. Frontend sends file in multipart/form-data
2. Django receives FileField
3. Saves to MEDIA_ROOT/products/
4. Generates unique filename
5. Returns media URL in response

**Files:**
- Product model: `koshk-byHany/backend/products/models.py` (image field)
- Upload handling: Django FileField handles automatically
- Media settings: `koshk-byHany/backend/config/settings.py` (MEDIA_ROOT, MEDIA_URL)
- Storage location: `koshk-byHany/backend/media/products/`

---

### Q: Where are uploaded files stored?
**A:** 
- **Development**: `koshk-byHany/backend/media/` directory
- **Production**: Should use cloud storage (S3, Cloudinary, etc.)

**Files:**
- Media root: `koshk-byHany/backend/media/`
- Settings: `koshk-byHany/backend/config/settings.py` (MEDIA_ROOT, MEDIA_URL)

---

### Q: How are images served?
**A:**
- **Development**: Django serves from media directory
- **URL Pattern**: `http://localhost:8000/media/products/filename.jpg`
- **Production**: Should use CDN/cloud storage

**Files:**
- URL config: `koshk-byHany/backend/config/urls.py` (static/media URL patterns)
- Settings: `koshk-byHany/backend/config/settings.py` (MEDIA_URL)

---

### Q: What file types are accepted for products?
**A:** Images only (jpg, jpeg, png, gif, webp). Can be restricted in serializer validation.

**Files:**
- Validation: Can add in `koshk-byHany/backend/products/serializers.py` (ProductSerializer.validate_image)
- Model: `koshk-byHany/backend/products/models.py` (image field)

---

### Q: How do I change to cloud storage (S3)?
**A:**
1. Install: `pip install django-storages boto3`
2. Configure in settings:
```python
DEFAULT_FILE_STORAGE = 'storages.backends.s3boto3.S3Boto3Storage'
AWS_ACCESS_KEY_ID = 'your-key'
AWS_SECRET_ACCESS_KEY = 'your-secret'
AWS_STORAGE_BUCKET_NAME = 'your-bucket'
```

**Files:**
- Settings: `koshk-byHany/backend/config/settings.py` (add storage config)
- Requirements: `koshk-byHany/backend/requirements.txt` (add django-storages)

---

## ⚠️ Error Handling

### Q: How are validation errors handled?
**A:** DRF serializers automatically validate data. If validation fails, returns 400 Bad Request with error details.

**Example Response:**
```json
{
  "email": ["This field is required."],
  "password": ["This field may not be blank."]
}
```

**Files:**
- Serializers: All `serializers.py` files (automatic validation)
- Custom validation: Can add `validate_<field>()` methods in serializers
- Example: `koshk-byHany/backend/users/serializers.py` (RegisterSerializer validation)

---

### Q: How are 404 errors handled?
**A:** When object not found, Django raises DoesNotExist exception. DRF converts to 404 response.

**Example:**
```python
try:
    product = Product.objects.get(slug=slug)
except Product.DoesNotExist:
    return Response({'error': 'Product not found'}, status=404)
```

**Files:**
- Views: All viewsets handle 404 automatically
- Custom handling: Can add in view methods

---

### Q: How are authentication errors handled?
**A:**
- **401 Unauthorized**: Invalid/expired token
- **403 Forbidden**: Valid token but insufficient permissions

**Frontend Handling:**
- 401: Triggers token refresh or redirects to login
- 403: Shows "Permission denied" message

**Files:**
- Backend: Django REST Framework handles automatically
- Frontend: `koshk-byHany/frontend/services/api.js` (error interceptor)

---

### Q: How are server errors handled?
**A:**
- **500 Internal Server Error**: Unhandled exceptions
- **Debug Mode**: Shows detailed error page
- **Production**: Shows generic error message, logs details

**Files:**
- Debug setting: `koshk-byHany/backend/config/settings.py` (DEBUG = True/False)
- Error logging: Django's built-in logging system

---

### Q: Where can I see error logs?
**A:**
- **Development**: Console output where Django server is running
- **Production**: Configure logging to file or external service

**Files:**
- Logging config: `koshk-byHany/backend/config/settings.py` (LOGGING setting)
- Log files: Can configure to write to specific directory

---

## ⚡ Performance & Optimization

### Q: How is database query optimization handled?
**A:** Uses Django ORM optimization techniques:
- `select_related()`: For foreign key relationships (JOIN)
- `prefetch_related()`: For reverse foreign keys (separate queries)
- `only()`: Fetch specific fields only
- `defer()`: Exclude specific fields

**Example:**
```python
products = Product.objects.select_related('seller', 'category').all()
```

**Files:**
- Optimized queries: Throughout view files
- Example: `koshk-byHany/backend/products/views.py` (ProductViewSet uses select_related)

---

### Q: How is pagination implemented?
**A:** DRF pagination returns pages of results instead of all at once.

**Configuration:**
```python
REST_FRAMEWORK = {
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 20
}
```

**Usage:**
```
GET /api/products/?page=1
GET /api/products/?page=2
```

**Files:**
- Settings: `koshk-byHany/backend/config/settings.py` (REST_FRAMEWORK pagination)
- Views: Pagination automatic for list views

---

### Q: How are images optimized?
**A:** Currently stores original images. Can add:
- Image compression (Pillow library)
- Multiple sizes (thumbnails)
- Lazy loading on frontend
- CDN for delivery

**Potential Improvements:**
- Add django-imagekit for automatic thumbnails
- Use Next.js Image component for optimization

**Files:**
- Current: `koshk-byHany/backend/products/models.py` (image field)
- Frontend: `koshk-byHany/frontend/app/products/[slug]/page.js` (image display)

---

### Q: Is caching implemented?
**A:** Not currently. Can add:
- Redis for session/data caching
- HTTP caching headers
- Query result caching
- Frontend state caching (partially done with Zustand)

**Files:**
- Cache config: Can add to `koshk-byHany/backend/config/settings.py`
- Frontend cache: `koshk-byHany/frontend/utils/cacheManager.js` (basic implementation)

---

### Q: How scalable is the architecture?
**A:**
**Current (Development):**
- Single server
- SQLite database
- Local file storage

**Scalability Path:**
1. Switch to PostgreSQL
2. Add Redis for caching
3. Use cloud storage (S3) for media
4. Add CDN for static/media files
5. Deploy multiple app servers behind load balancer
6. Use managed database service
7. Add message queue (Celery) for async tasks

**Files:**
- Current settings: `koshk-byHany/backend/config/settings.py`

---

## 🐛 Troubleshooting

### Q: Frontend can't connect to backend
**A:**
**Check:**
1. Backend is running on port 8000
2. Frontend .env.local has correct API URL
3. CORS is configured in backend settings
4. No firewall blocking localhost connections

**Files:**
- Backend CORS: `koshk-byHany/backend/config/settings.py` (CORS_ALLOWED_ORIGINS)
- Frontend config: `koshk-byHany/frontend/.env.local`
- API service: `koshk-byHany/frontend/services/api.js`

---

### Q: "Token has expired" error
**A:** Access token expired (60 min). Should automatically refresh using refresh token.

**Solutions:**
1. Wait for automatic refresh
2. Logout and login again
3. Check token expiry settings in backend

**Files:**
- Token settings: `koshk-byHany/backend/config/settings.py` (SIMPLE_JWT ACCESS_TOKEN_LIFETIME)
- Refresh logic: `koshk-byHany/frontend/services/api.js` (response interceptor)

---

### Q: "CSRF verification failed" error
**A:** Typically not an issue for API endpoints. If occurs:
1. Check CSRF_TRUSTED_ORIGINS in settings
2. Ensure using JWT authentication, not session auth
3. For form submissions, include CSRF token

**Files:**
- CSRF settings: `koshk-byHany/backend/config/settings.py`

---

### Q: Database migrations fail
**A:**
**Common causes:**
1. Migration conflicts
2. Database locked
3. Missing dependencies

**Solutions:**
```bash
# Check migration status
python manage.py showmigrations

# Fake migration if needed (careful!)
python manage.py migrate --fake <app_name> <migration_number>

# Reset migrations (loses data!)
# Delete db.sqlite3 and migrations, then recreate
```

**Files:**
- Migration files: `koshk-byHany/backend/{app}/migrations/`

---

### Q: "Module not found" errors
**A:**
**Backend:**
```bash
pip install -r requirements.txt
```

**Frontend:**
```bash
npm install
```

**Files:**
- Backend deps: `koshk-byHany/backend/requirements.txt`
- Frontend deps: `koshk-byHany/frontend/package.json`

---

### Q: Images not displaying
**A:**
**Check:**
1. Image uploaded successfully (exists in media/products/)
2. MEDIA_URL configured correctly
3. Django serving media files in development
4. Image URL in product data is correct

**Files:**
- Media settings: `koshk-byHany/backend/config/settings.py` (MEDIA_ROOT, MEDIA_URL)
- URL config: `koshk-byHany/backend/config/urls.py` (media serving in development)
- Storage location: `koshk-byHany/backend/media/products/`

---

### Q: Port already in use
**A:**
**Backend (port 8000):**
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <pid> /F

# Linux/Mac
lsof -ti:8000 | xargs kill -9
```

**Frontend (port 3000):**
```bash
# Windows
netstat -ano | findstr :3000
taskkill /PID <pid> /F

# Linux/Mac
lsof -ti:3000 | xargs kill -9
```

---

## 🚀 Deployment

### Q: How do I prepare for production?
**A:**
**Backend:**
1. Set DEBUG = False
2. Set strong SECRET_KEY
3. Configure ALLOWED_HOSTS
4. Switch to PostgreSQL
5. Set up proper CORS origins
6. Configure static/media file serving (Whitenoise/CDN)
7. Set up environment variables
8. Configure gunicorn/uWSGI

**Frontend:**
1. Set production API URL
2. Build for production: `npm run build`
3. Optimize images
4. Enable analytics
5. Configure error tracking

**Files:**
- Backend settings: `koshk-byHany/backend/config/settings.py`
- Frontend config: `koshk-byHany/frontend/.env.local` (create .env.production)

---

### Q: What environment variables are needed for production?
**A:**
**Backend:**
```
DEBUG=False
SECRET_KEY=<strong-random-key>
DATABASE_URL=postgresql://...
ALLOWED_HOSTS=yourdomain.com
CORS_ALLOWED_ORIGINS=https://yourdomain.com
AWS_ACCESS_KEY_ID=<if-using-s3>
AWS_SECRET_ACCESS_KEY=<if-using-s3>
AWS_STORAGE_BUCKET_NAME=<if-using-s3>
```

**Frontend:**
```
NEXT_PUBLIC_API_URL=https://api.yourdomain.com
```

**Files:**
- Backend example: `koshk-byHany/backend/.env.example`
- Frontend example: `koshk-byHany/frontend/.env.example`

---

### Q: How do I deploy to Heroku/Railway/Render?
**A:**
1. Create account on platform
2. Create new app
3. Connect GitHub repository (if available)
4. Set environment variables
5. Configure build commands
6. Deploy

**Build Commands:**
- Backend: `pip install -r requirements.txt && python manage.py migrate`
- Frontend: `npm install && npm run build`

**Start Commands:**
- Backend: `gunicorn config.wsgi:application`
- Frontend: `npm start`

**Files:**
- Dockerfile backend: `koshk-byHany/backend/Dockerfile`
- Dockerfile frontend: `koshk-byHany/frontend/Dockerfile`

---

### Q: How do I use Docker for deployment?
**A:**
Backend and frontend have Dockerfiles. Can use docker-compose to run both:

```yaml
version: '3.8'
services:
  backend:
    build: ./koshk-byHany/backend
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql://...
      
  frontend:
    build: ./koshk-byHany/frontend
    ports:
      - "3000:3000"
    environment:
      - NEXT_PUBLIC_API_URL=http://backend:8000/api
```

**Files:**
- Backend Dockerfile: `koshk-byHany/backend/Dockerfile`
- Frontend Dockerfile: `koshk-byHany/frontend/Dockerfile`
- Docker compose: Can create `docker-compose.yml` at root

---

### Q: How do I backup the database?
**A:**
**SQLite:**
```bash
cp db.sqlite3 db_backup_$(date +%Y%m%d).sqlite3
```

**PostgreSQL:**
```bash
pg_dump $DATABASE_URL > backup.sql
```

**Django dumpdata:**
```bash
python manage.py dumpdata > backup.json
python manage.py loaddata backup.json  # To restore
```

**Files:**
- Database: `koshk-byHany/backend/db.sqlite3`

---

## 📚 Additional Resources

### Q: Where can I find more documentation?
**A:**
- **Project Structure**: `PROJECT-STRUCTURE.md`
- **Feature Guide**: `FEATURE-GUIDE.md`
- **Backend Cycle**: `BACKEND-CYCLE-EXPLAINED.md`
- **This Q&A**: `PROJECT-QA.md`

---

### Q: What external documentation should I read?
**A:**
- **Django**: https://docs.djangoproject.com/
- **Django REST Framework**: https://www.django-rest-framework.org/
- **Next.js**: https://nextjs.org/docs
- **React**: https://react.dev/
- **Tailwind CSS**: https://tailwindcss.com/docs
- **Zustand**: https://github.com/pmndrs/zustand

---

### Q: How do I contribute to this project?
**A:**
1. Clone repository
2. Create feature branch
3. Make changes
4. Test thoroughly
5. Commit with clear message
6. Create pull request

**Git Workflow:**
```bash
git checkout -b feature/new-feature
# Make changes
git add .
git commit -m "Add new feature"
git push origin feature/new-feature
```

---

### Q: Who do I contact for support?
**A:** 
- **GitHub**: https://github.com/AdhamHossamm/koshk-ecommerce-platform (Private repo)
- **Project Owner**: Check repository settings for contact info

---

## 🎯 Quick Reference

### Common Commands

**Backend:**
```bash
python manage.py runserver              # Start server
python manage.py migrate                # Apply migrations
python manage.py makemigrations         # Create migrations
python manage.py createsuperuser        # Create admin user
python manage.py shell                  # Django shell
python manage.py collectstatic          # Collect static files
```

**Frontend:**
```bash
npm run dev                             # Development server
npm run build                           # Production build
npm start                               # Start production server
npm run lint                            # Run ESLint
```

### Important File Locations

**Backend Configuration:**
- Settings: `koshk-byHany/backend/config/settings.py`
- URLs: `koshk-byHany/backend/config/urls.py`
- Database: `koshk-byHany/backend/db.sqlite3`

**Frontend Configuration:**
- Next.js config: `koshk-byHany/frontend/next.config.js`
- Tailwind config: `koshk-byHany/frontend/tailwind.config.js`
- Environment: `koshk-byHany/frontend/.env.local`

**Key Models:**
- User: `koshk-byHany/backend/users/models.py`
- Product: `koshk-byHany/backend/products/models.py`
- Order: `koshk-byHany/backend/orders/models.py`
- Seller: `koshk-byHany/backend/sellers/models.py`

---

**Last Updated**: November 15, 2025
**Document Version**: 1.0
**Total Questions Answered**: 150+

