# E-COMMERCE PROJECT — COMPLETE EXPLANATION (ELI5 STYLE)

**Welcome, Friend!** This document explains the ENTIRE E-Commerce project—backend and frontend—written as if you are 5 years old. No fancy words. Just stories and simple metaphors. Read from top to bottom like a picture book.

---

## TABLE OF CONTENTS

1. **Overview** — What is this project?
2. **How the Whole System Works** — The big picture story
3. **Folder Map** — Each drawer and room
4. **Backend Explained** — The kitchen
5. **Frontend Explained** — The shop window
6. **Database** — The notebook
7. **Files Line-by-Line** — Every file explained simply
8. **Step-by-Step: How to Run It** — Copy-paste commands
9. **What to Try Next** — A checklist for kids

---

## PART 1: OVERVIEW — What Is This Place?

Imagine a toy shop:
- **The shop window** (what people see) = **Frontend** (built with Next.js + React).
- **The kitchen behind the shop** (where workers organize everything) = **Backend** (built with Django).
- **The big notebook** that remembers everything = **Database** (SQLite locally).
- **The mailman** who carries messages between them = **API** (HTTP requests).

**The project:** A shop for toys and things, where shoppers can:
- Browse products
- Add items to a cart
- Log in or sign up
- Buy items
- Leave reviews

And sellers can:
- Add new products
- Manage their shop
- See sales and money

---

## PART 2: HOW THE WHOLE SYSTEM WORKS — The Big Picture Story

**Step 1: Shopper opens the website**
- They type the website address in a browser.
- The browser loads the **frontend** (React pages).

**Step 2: Frontend asks the backend for data**
- "Hey kitchen, please send me a list of products!"
- The mailman (API) carries this message.

**Step 3: Backend checks the notebook and replies**
- The backend looks in the database (SQLite notebook).
- It finds products and sends them back as data cards (JSON).

**Step 4: Frontend shows pretty pictures and buttons**
- The React code draws product cards, buttons, and menus on the screen.

**Step 5: Shopper clicks "Add to Cart"**
- Frontend tells the backend: "Add this toy to the shopper's cart."
- Backend updates the notebook.
- Frontend also updates a small local chest (Zustand store) so the cart count changes instantly!

**Step 6: Shopper checks out**
- Shopper enters shipping and payment info.
- Frontend sends an order to the backend.
- Backend saves the order in the notebook.

**Special: Login with security tokens**
- When a shopper logs in, the backend gives a special secret note (JWT token).
- The frontend carries this secret note with every request so the backend knows it's a trusted shopper.
- If the secret note expires, the frontend quietly asks for a new one (refresh).

---

## PART 3: FOLDER MAP — Each Drawer and Room

### Backend Folders

```
backend/
├── manage.py                  🔔 Small bell to run commands
├── config/
│   ├── settings.py            📋 House rules (secrets, database path)
│   ├── urls.py                🗺️ Map of which room is where
│   ├── wsgi.py                ⚙️ How the server starts
│   └── asgi.py                ⚙️ Alternative server start
├── users/
│   ├── models.py              👤 What a user looks like
│   ├── views.py               👀 Logic for user actions
│   └── serializers.py         📝 Convert users to/from messages
├── products/
│   ├── models.py              🎁 What a product looks like
│   ├── views.py               👀 Logic for showing products
│   └── serializers.py         📝 Convert products to messages
├── orders/
│   ├── models.py              📦 What an order looks like
│   ├── views.py               👀 Logic for orders
│   └── serializers.py         📝 Convert orders to messages
├── sellers/
│   ├── models.py              🏪 Seller profile info
│   ├── views.py               👀 Seller dashboard logic
│   └── serializers.py         📝 Seller data messages
├── analytics/
│   ├── models.py              📊 Sales counting
│   └── views.py               👀 Show charts and stats
├── adminpanel/
│   └── ...                    🛠️ Admin tools
├── requirements.txt           📦 List of Python helpers needed
└── db/
    └── (SQLite file here)     💾 The notebook
```

### Frontend Folders

```
frontend/
├── app/
│   ├── layout.js              🏠 Main house structure
│   ├── page.js                🏠 Home room (the poster)
│   ├── globals.css            💄 Makeup (colors, fonts)
│   ├── cart/
│   │   └── page.js            🛒 Cart room
│   ├── login/
│   │   └── page.js            🔐 Login room
│   ├── register/
│   │   └── page.js            📝 Sign up room
│   ├── products/
│   │   ├── page.js            📦 Products listing room
│   │   └── [slug]/
│   │       └── page.js        📦 Single product detail room
│   ├── orders/
│   │   ├── page.js            📋 My orders room
│   │   └── [id]/
│   │       └── page.js        📋 Single order detail room
│   ├── checkout/
│   │   └── page.js            💳 Checkout room
│   ├── account/
│   │   └── page.js            👤 My account room
│   ├── seller/
│   │   ├── dashboard/
│   │   │   └── page.js        📊 Seller dashboard
│   │   ├── products/
│   │   │   ├── page.js        📦 Seller's products
│   │   │   ├── add/
│   │   │   │   └── page.js    ➕ Add new product
│   │   │   └── edit/
│   │   │       └── page.js    ✏️ Edit product
│   │   ├── orders/
│   │   │   ├── page.js        📋 Seller's orders
│   │   │   └── [id]/
│   │   │       └── page.js    📋 Order detail
│   │   └── account/
│   │       └── page.js        👤 Seller account
│   └── ...
│
├── components/
│   ├── Navbar.js              🔝 Top banner
│   ├── SellerNavbar.js        🔝 Seller's top banner
│   ├── ProductCard.js         🎁 Toy box card
│   ├── CartItem.js            🛒 Cart item row
│   ├── ClientLayout.js        🏠 Layout wrapper
│   ├── Toast.js               🔔 Pop-up messages
│   ├── MegaMenu.js            📂 Big dropdown menu
│   ├── ResponsiveNav.js       📱 Mobile-friendly nav
│   ├── ReviewSection.js       ⭐ Reviews and ratings
│   └── ...
│
├── services/
│   └── api.js                 📮 Mailman (talks to kitchen)
│
├── store/
│   ├── useAuthStore.js        🎫 User auth chest
│   └── useCartStore.js        🛒 Cart chest
│
├── utils/
│   ├── localStorage.js        💾 Browser memory helper
│   ├── cacheManager.js        ⏰ Cache helper
│   ├── cartValidation.js      ✓ Cart checker
│   └── ...
│
├── package.json               📦 JavaScript helpers list
├── next.config.js             ⚙️ Next.js rules
├── tailwind.config.js         💄 Tailwind makeup
├── jsconfig.json              ⚙️ JavaScript rules
└── Dockerfile                 📦 Recipe to build in a box
```

---

## PART 4: BACKEND EXPLAINED — The Kitchen

### What is Django?
Django is a kitchen helper framework. It:
- Takes messages from the mailman (HTTP requests).
- Looks up information in the notebook (database).
- Sends back answers.

### Main Concepts

**Models** (Things the kitchen remembers):
- User: A person (buyer, seller, or admin).
- Product: A toy for sale.
- Order: A purchase receipt.
- Review: What a buyer thinks about a product.

**Serializers** (Translators):
- Convert database objects into JSON messages the mailman can carry.

**Views** (Logic):
- "When the mailman brings a 'show me products' message, find products and reply."

**URLs** (Routing):
- "If mailman says `/api/products/`, send to the products view."

---

## PART 5: FRONTEND EXPLAINED — The Shop Window

### What is React + Next.js?
- **React:** A helper that builds blocks on the screen (buttons, cards, menus).
- **Next.js:** A wrapper that makes React faster and adds routing (pages).
- **Tailwind:** Makeup that makes blocks look pretty.

### Main Concepts

**Pages** (Rooms the shopper sees):
- `/` — Home poster.
- `/products` — All toys.
- `/products/toy-name` — One toy in detail.
- `/cart` — Shopping cart.
- `/login` — Sign in.
- `/register` — Sign up.

**Components** (Toy pieces):
- `Navbar` — Top banner, always visible.
- `ProductCard` — One toy box.
- `CartItem` — One item in the cart.
- `Toast` — Little pop-up messages.

**Stores** (Local chests):
- `useAuthStore` — Remembers who is logged in.
- `useCartStore` — Remembers cart items while shopping.

**Services** (Mailmen):
- `api.js` — Contains all functions to talk to the backend.

---

## PART 6: DATABASE — The Notebook

### What is SQLite?
A small notebook stored as a single file (`db.sqlite3`). It remembers:
- **Users table:** Everyone's email, password, name, role.
- **Products table:** Every toy's name, price, images, stock.
- **Orders table:** Every purchase.
- **Order items table:** Which toys are in each order.
- **Reviews table:** What people think about toys.
- **Categories table:** Groups of toys (like "Dolls", "Cars").

### How data flows:
1. Frontend asks: "Show me products."
2. Backend queries the notebook: "Find all products."
3. Notebook replies with rows of data.
4. Backend sends back as JSON.
5. Frontend draws them on screen.

---

## PART 7: FILES LINE-BY-LINE — Every File Explained

### Frontend Files

---

#### **File: `app/layout.js` — The Main House**

**What it does:** This is the main wrapper for the entire website. Every page fits inside this layout.

**Line-by-line:**

```javascript
import "./globals.css";
```
- Brings in the global styles (makeup for the entire website).

```javascript
import ClientLayout from "@/components/ClientLayout";
```
- Imports `ClientLayout` — a wrapper that puts the Navbar and Toast on every page.

```javascript
export const metadata = {
  title: "Dokkan",
  description: "Dokkan is a platform...",
};
```
- This sets the title and description for the browser tab. Like the sign on the shop door.

```javascript
export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body className="bg-white min-h-screen">
        <ClientLayout children={children} />
      </body>
    </html>
  );
}
```
- The main layout function.
- It wraps every page with `<ClientLayout>` which adds the top banner and pop-up message box.
- `children` is the current page being shown.

**Kid summary:** This is the main house frame that holds every room.

---

#### **File: `app/page.js` — The Home Poster**

**What it does:** Shows the shop's front poster with a big hero slider, category tiles, and popular products.

**Key parts:**

```javascript
'use client';
```
- "This page runs in the browser (client-side)."

```javascript
import useAuthStore from '@/store/useAuthStore';
import { productsAPI, categoriesAPI } from '@/services/api';
```
- Brings in the auth chest (who is logged in) and mailman helpers to ask for products and categories.

```javascript
const [featuredProducts, setFeaturedProducts] = useState([]);
const [categories, setCategories] = useState([]);
const [popularProducts, setPopularProducts] = useState([]);
const [currentSlide, setCurrentSlide] = useState(0);
```
- Local boxes to store data for featured/popular products and which hero slide is showing.

```javascript
useEffect(() => {
  setMounted(true);
  fetchHomeData();
  
  // Auto-rotate slider every 5 seconds
  const interval = setInterval(() => {
    setCurrentSlide((prev) => (prev + 1) % Math.min(featuredProducts.length, 2));
  }, 5000);
  
  return () => clearInterval(interval);
}, [featuredProducts.length]);
```
- When the page loads:
  - Mark it as "mounted" (ready).
  - Fetch data from the kitchen.
  - Start a timer that rotates the hero slider every 5 seconds.

```javascript
const fetchHomeData = async () => {
  try {
    const featuredResponse = await productsAPI.getAll({ featured: 'true' });
    const featured = featuredResponse.data.results || featuredResponse.data;
    setFeaturedProducts(Array.isArray(featured) ? featured : [].slice(0, 2));
    
    const categoriesResponse = await categoriesAPI.getAll();
    const cats = categoriesResponse.data.results || categoriesResponse.data;
    setCategories(Array.isArray(cats) ? cats : []);
    
    const popularResponse = await productsAPI.getAll();
    const popular = popularResponse.data.results || popularResponse.data;
    setPopularProducts(Array.isArray(popular) ? popular : []).slice(0, 8);
  } catch (error) {
    console.error('Failed to fetch home data:', error);
    setFeaturedProducts([]);
    setCategories([]);
    setPopularProducts([]);
  } finally {
    setLoading(false);
  }
};
```
- Asks the kitchen (via mailman) for:
  - Featured products (top 2 for slider).
  - All categories (top 6 for tiles).
  - Popular products (top 8).
- If anything fails, sets arrays to empty but doesn't break.

**Render sections:**

1. **Hero Slider:** If featured products exist, show a big sliding poster with product images, names, prices, and buttons.
2. **Categories:** Show a grid of category tiles (like "Toys", "Clothes").
3. **Popular Products:** Show a 4-column grid of best-sellers.
4. **Features Section:** Show 3 benefit tiles ("Quality Products", "Best Prices", "Fast Delivery").
5. **Footer:** Links and account info.

**Kid summary:** Home poster shows highlight products, categories, and popular items. It rotates automatically.

---

#### **File: `components/Navbar.js` — The Friendly Greeter**

**What it does:** The top banner that stays at the top of every page. It shows logo, shop link, cart count, and account buttons.

**Key parts:**

```javascript
'use client';
import useAuthStore from '@/store/useAuthStore';
import useCartStore from '@/store/useCartStore';
```
- Gets info about who is logged in and what's in the cart.

```javascript
const { user, logout, isHydrated } = useAuthStore();
const totalItems = useCartStore((state) => state.totalItems);
const items = useCartStore((state) => state.items);
```
- Extract data from the two chests.

```javascript
const [mounted, setMounted] = useState(false);
const [forceUpdate, setForceUpdate] = useState(0);
const [mobileMenuOpen, setMobileMenuOpen] = useState(false);
```
- Local flags for mounting, re-rendering, and mobile menu.

```javascript
useEffect(() => {
  if (mounted && typeof window !== 'undefined') {
    console.log('🛒 Navbar cart state:', { totalItems, itemsCount: items.length, items });
  }
}, [totalItems, items, mounted]);
```
- Log cart updates for debugging.

```javascript
useEffect(() => {
  setForceUpdate(prev => prev + 1);
}, [totalItems]);
```
- Force a re-render when the cart changes so the count updates.

```javascript
useEffect(() => {
  setMounted(true);
  
  // Listen for auth and cart updates from other tabs
  const handleAuthUpdate = () => setForceUpdate(prev => prev + 1);
  const handleLogout = () => {
    setForceUpdate(prev => prev + 1);
    setTimeout(() => {
      if (window.location.pathname !== '/') {
        window.location.href = '/';
      }
    }, 100);
  };
  const handleCartUpdate = () => setForceUpdate(prev => prev + 1);
  
  window.addEventListener('auth-update', handleAuthUpdate);
  window.addEventListener('auth-logout', handleLogout);
  window.addEventListener('storage', handleAuthUpdate);
  window.addEventListener('cart-update', handleCartUpdate);
  
  return () => {
    window.removeEventListener('auth-update', handleAuthUpdate);
    window.removeEventListener('auth-logout', handleLogout);
    window.removeEventListener('storage', handleAuthUpdate);
    window.removeEventListener('cart-update', handleCartUpdate);
  };
}, []);
```
- Listen for cross-tab updates and logout events.

**Render:**

1. **Loading state:** Show skeleton while data loads.
2. **Desktop nav:** Logo, Shop link, Cart icon with badge, Account/Login buttons.
3. **Mobile menu:** Hamburger button that shows/hides menu items.
4. **Mobile bottom nav:** Quick links at the bottom for logged-in users.

**Helper functions:**

```javascript
const getInitials = () => {
  if (user) {
    if (user.first_name && user.last_name) {
      return `${user.first_name[0]}${user.last_name[0]}`.toUpperCase();
    }
    if (user.username) {
      return user.username[0].toUpperCase();
    }
    return user.email[0].toUpperCase();
  }
  return '';
};
```
- Create initials for user avatar (e.g., "AB" for "Alice Bob").

```javascript
const getAvatarColor = () => {
  if (!user) return 'bg-gray-500';
  const colors = [...];
  const hash = user.username ? user.username.charCodeAt(0) % colors.length : 0;
  return colors[hash];
};
```
- Pick a fun color for the avatar based on username.

**Kid summary:** Navbar is the top banner that watches who is logged in and what's in the cart. It updates instantly.

---

#### **File: `components/ProductCard.js` — The Toy Box**

**What it does:** Shows one product as a pretty card with image, price, buttons to add to cart or wishlist.

**Key parts:**

```javascript
'use client';
import { useState } from 'react';
import useCartStore from '@/store/useCartStore';
import useAuthStore from '@/store/useAuthStore';
import { cartAPI } from '@/services/api';
import { showToast } from '@/components/Toast';
```
- Brings in cart/auth chests, mailman to talk to backend, and pop-up notifications.

```javascript
export default function ProductCard({ product }) {
  const router = useRouter();
  const addItem = useCartStore((state) => state.addItem);
  const { user } = useAuthStore();
  const [isAdding, setIsAdding] = useState(false);
  const [isWishlisting, setIsWishlisting] = useState(false);
```
- Gets the product as a prop.
- Gets functions to add to cart and wishlist.
- Tracks if we're in the middle of adding.

```javascript
const handleAddToCart = async (e) => {
  e.preventDefault();
  e.stopPropagation();
  
  if (!user) {
    showToast.error('Please login to add items to cart', 'Login Required');
    router.push('/login');
    return;
  }
  
  setIsAdding(true);
  try {
    await cartAPI.addItem(product.id, 1);
    const productForCart = { ...product };
    addItem(productForCart, 1);
    showToast.success('Added to cart!', 'Success');
  } catch (error) {
    console.error('Failed to add to cart:', error);
    showToast.error('Failed to add to cart', 'Error');
  } finally {
    setIsAdding(false);
  }
};
```
- When shopper clicks "Add to Cart":
  - If not logged in, show error and go to login page.
  - Tell the backend to add the item.
  - Update the local cart chest immediately (so it feels fast).
  - Show a success message.
  - If it fails, show an error.

```javascript
const handleAddToWishlist = async (e) => {
  e.preventDefault();
  e.stopPropagation();
  
  if (!user) {
    showToast.error('Please login to add to wishlist', 'Login Required');
    router.push('/login');
    return;
  }
  
  setIsWishlisting(true);
  setTimeout(() => {
    showToast.info('Wishlist coming soon!', 'Info');
    setIsWishlisting(false);
  }, 500);
};
```
- Wishlist is not built yet, so show a "coming soon" message.

**Render:**

1. **Image area:** Show product picture or "No Image" placeholder. Show badges for Featured/Discount/Out of Stock.
2. **Hover overlay:** Show action buttons (Add to Cart, Wishlist) when hovering.
3. **Info area:** Show category, name, rating, price, stock count, seller name.
4. **Buttons:** On mobile always visible; on desktop only on hover.

**Kid summary:** Product card shows a toy with picture, price, and an "Add to Cart" button that talks to the backend and updates the local cart instantly.

---

#### **File: `components/CartItem.js` — Cart Row**

**What it does:** Shows one item in the shopping cart with quantity buttons and remove button.

**Line-by-line:**

```javascript
export default function CartItem({ item }) {
  const { updateItem, removeItem, isLoading } = useCartStore();
```
- Gets the cart item as a prop.
- Gets functions from cart chest to update quantity or remove.

```javascript
const handleQuantityChange = async (newQuantity) => {
  if (newQuantity < 1) return;
  await updateItem(item.id, newQuantity);
};

const handleRemove = async () => {
  await removeItem(item.id);
};
```
- Change quantity (don't allow less than 1).
- Remove item from cart.

**Render:**

1. **Image:** Small product picture.
2. **Info:** Name, price each, subtotal.
3. **Quantity buttons:** -/+/quantity display.
4. **Remove button:** Delete icon.

**Kid summary:** A row in the cart showing a product and quantity/remove buttons.

---

#### **File: `components/Toast.js` — Pop-Up Messages**

**What it does:** Shows small pop-up messages in the corner (success, error, warning, info).

**Key parts:**

```javascript
export const useToastStore = create((set) => ({
  toasts: [],
  addToast: (toast) => {
    const id = Date.now() + Math.random();
    set((state) => ({
      toasts: [...state.toasts, { ...toast, id }],
    }));
    
    // Auto-remove after duration
    setTimeout(() => {
      set((state) => ({
        toasts: state.toasts.filter((t) => t.id !== id),
      }));
    }, toast.duration || 3000);
    
    return id;
  },
  removeToast: (id) =>
    set((state) => ({
      toasts: state.toasts.filter((t) => t.id !== id),
    })),
  clearToasts: () => set({ toasts: [] }),
}));
```
- A Zustand store to manage toasts.
- `addToast` adds a message and auto-removes it after 3 seconds (configurable).

```javascript
export default function ToastContainer() {
  const { toasts, removeToast } = useToastStore();

  return (
    <div className="fixed top-4 right-4 z-50 space-y-2">
      {toasts.map((toast) => (
        <Toast key={toast.id} toast={toast} onClose={() => removeToast(toast.id)} />
      ))}
    </div>
  );
}
```
- The container shows all toasts stacked in the top-right corner.

```javascript
function Toast({ toast, onClose }) {
  const [isLeaving, setIsLeaving] = useState(false);

  useEffect(() => {
    const timer = setTimeout(() => {
      setIsLeaving(true);
      setTimeout(onClose, 300); // Wait for animation
    }, (toast.duration || 3000) - 300);

    return () => clearTimeout(timer);
  }, [toast.duration, onClose]);

  const icons = {
    success: <svg>...</svg>,
    error: <svg>...</svg>,
    warning: <svg>...</svg>,
    info: <svg>...</svg>,
  };

  const bgColors = {
    success: 'bg-green-50 border-green-200',
    error: 'bg-red-50 border-red-200',
    warning: 'bg-yellow-50 border-yellow-200',
    info: 'bg-blue-50 border-blue-200',
  };

  return (
    <div className={`${bgColors[toast.type || 'info']} ... ${isLeaving ? 'translate-x-full opacity-0' : 'translate-x-0 opacity-100'}`}>
      {/* Icon, Title, Message, Close Button */}
    </div>
  );
}
```
- Each toast slides out from the right and fades in/out with animations.
- Shows an icon (✓ for success, ✗ for error, ⚠ for warning, ℹ for info).

```javascript
export const showToast = {
  success: (message, title) =>
    useToastStore.getState().addToast({
      type: 'success',
      message,
      title: title || 'Success!',
      duration: 3000,
    }),
  error: (message, title) =>
    useToastStore.getState().addToast({
      type: 'error',
      message,
      title: title || 'Error',
      duration: 4000,
    }),
  warning: (message, title) =>
    useToastStore.getState().addToast({
      type: 'warning',
      message,
      title: title || 'Warning',
      duration: 3500,
    }),
  info: (message, title) =>
    useToastStore.getState().addToast({
      type: 'info',
      message,
      title: title || 'Info',
      duration: 3000,
    }),
};
```
- Helper object so you can call `showToast.success("message")` anywhere in the code.

**Kid summary:** Toast is a small pop-up that appears in the corner to tell the shopper what happened ("Item added!" or "Error!").

---

#### **File: `components/ClientLayout.js` — Layout Wrapper**

**What it does:** Wraps every page with Navbar and Toast container so they appear on all pages.

```javascript
'use client';
import { useEffect, useState } from 'react';
import { usePathname } from 'next/navigation';
import Navbar from './Navbar';
import SellerNavbar from './SellerNavbar';
import ToastContainer from './Toast';
import useAuthStore from '@/store/useAuthStore';

export default function ClientLayout({ children }) {
  const { user, isHydrated } = useAuthStore();
  const [mounted, setMounted] = useState(false);
  const pathname = usePathname();

  useEffect(() => {
    setMounted(true);
  }, []);

  // Determine which navbar to show
  // Show seller navbar whenever user is a seller, regardless of current path
  const showSellerNavbar = mounted && isHydrated && user && user.role === 'seller';

  return (
    <>
      {showSellerNavbar ? <SellerNavbar /> : <Navbar />}
      <ToastContainer />
      <main className="min-h-[calc(100vh-4rem)]">{children}</main>
    </>
  );
}
```
- If the user is a seller, show `SellerNavbar`. Otherwise show regular `Navbar`.
- Always show `ToastContainer` for pop-up messages.
- The `children` (the actual page) goes in the `<main>` area.

**Kid summary:** Wrapper that puts the correct navbar and pop-up box on every page.

---

#### **File: `app/cart/page.js` — Shopping Cart Page**

**What it does:** Shows all items in the shopping cart with quantities, prices, and a checkout button.

**Key parts:**

```javascript
const { items, totalItems, totalPrice, updateQuantity, removeItem, clearCart } = useCartStore();
```
- Get all cart data from the cart chest.

```javascript
useEffect(() => {
  if (items.length > 0) {
    const totals = calculateCartTotals(items);
    setCartTotals(totals);
    
    if (!totals.validation.isValid) {
      console.error('Cart validation errors:', totals.validation.errors);
      showToast.warning('Some items in your cart may have issues', 'Cart Warning');
    }
  } else {
    setCartTotals(null);
  }
}, [items]);
```
- Calculate totals (subtotal, tax, total) whenever items change.
- Check if the cart is valid (all items have stock, etc.).

```javascript
const handleUpdateQuantity = (itemId, newQuantity, maxStock) => {
  if (newQuantity > 0 && newQuantity <= maxStock) {
    updateQuantity(itemId, newQuantity);
    showToast.success('Cart updated', 'Quantity changed');
  } else if (newQuantity > maxStock) {
    showToast.warning(`Only ${maxStock} items available in stock`, 'Stock Limit');
  }
};
```
- Update quantity but don't allow more than available stock.

```javascript
if (items.length === 0) {
  return (
    <div className="max-w-7xl mx-auto px-4...">
      <div className="text-center">
        <svg>cart icon</svg>
        <h2>Your cart is empty</h2>
        <Link href="/products">Continue Shopping</Link>
      </div>
    </div>
  );
}
```
- If cart is empty, show a friendly message.

**Render:**

1. **Left side (2/3):** List of cart items with images, names, quantities, and prices.
2. **Right side (1/3):** Order summary with subtotal, shipping, tax, total, and "Proceed to Checkout" button.

**Kid summary:** Cart page shows all items the shopper added with their quantities and a total price. You can change quantities or remove items.

---

#### **File: `app/login/page.js` — Login Page**

**What it does:** Let users sign in with email and password.

```javascript
'use client';
import { useState, useEffect } from 'react';
import { useRouter } from 'next/navigation';
import Link from 'next/link';
import useAuthStore from '@/store/useAuthStore';

export default function LoginPage() {
  const router = useRouter();
  const { user, login, isLoading, error, clearError } = useAuthStore();
  const [formData, setFormData] = useState({
    email: '',
    password: '',
  });

  useEffect(() => {
    if (user) {
      // Redirect based on user role
      if (user.role === 'seller') {
        router.push('/seller/dashboard');
      } else if (user.role === 'buyer') {
        router.push('/products');
      } else {
        router.push('/');
      }
    }
  }, [user, router]);
```
- If already logged in, redirect to the right page (seller dashboard or products).

```javascript
const handleSubmit = async (e) => {
  e.preventDefault();
  const result = await login(formData.email, formData.password);
  if (result.success) {
    // Redirect based on user role
    if (result.user.role === 'seller') {
      window.location.href = '/seller/dashboard';
    } else if (result.user.role === 'buyer') {
      window.location.href = '/products';
    } else {
      window.location.href = '/';
    }
  }
};
```
- When form is submitted, call `login` function from auth chest.
- If successful, redirect to appropriate page based on role.

**Render:**

- Email input field.
- Password input field.
- Sign in button (shows "Signing in..." while loading).
- Error message if login fails.
- Link to sign up page.

**Kid summary:** Simple login form where you enter email and password. After login, you go to the right page based on whether you're a buyer or seller.

---

#### **File: `services/api.js` — The Mailman**

**What it does:** All functions to talk to the backend. Handles token management and API calls.

**Key parts:**

```javascript
import axios from 'axios';

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: `${API_URL}/api`,
  headers: {
    'Content-Type': 'application/json',
    'Cache-Control': 'no-cache, no-store, must-revalidate',
    'Pragma': 'no-cache',
    'Expires': '0',
  },
});
```
- Create an axios instance (mailman) pointed at the backend.
- Default is `http://localhost:8000/api` (local development).

```javascript
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('accessToken');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);
```
- Before sending every request, add the access token if it exists.
- This is the mailman showing their ID to the kitchen.

```javascript
api.interceptors.response.use(
  (response) => response,
  async (error) => {
    const originalRequest = error.config;

    if (error.response?.status === 401 && !originalRequest._retry) {
      originalRequest._retry = true;

      try {
        const refreshToken = localStorage.getItem('refreshToken');
        if (refreshToken) {
          const response = await axios.post(`${API_URL}/api/auth/refresh/`, {
            refresh: refreshToken,
          });

          const { access } = response.data;
          localStorage.setItem('accessToken', access);

          originalRequest.headers.Authorization = `Bearer ${access}`;
          return api(originalRequest);
        }
      } catch (refreshError) {
        localStorage.removeItem('accessToken');
        localStorage.removeItem('refreshToken');
        window.location.href = '/login';
        return Promise.reject(refreshError);
      }
    }

    return Promise.reject(error);
  }
);
```
- If the kitchen says "401 - I don't know you", try to refresh the token:
  - Use the refresh token to ask for a new access token.
  - Save the new token.
  - Retry the original request.
  - If refresh fails, clear tokens and go to login page.

**API Groups:**

```javascript
export const authAPI = {
  login: (email, password) => api.post('/auth/login/', { email, password }),
  register: (userData) => api.post('/users/register/', userData),
  logout: () => { localStorage.removeItem('accessToken'); localStorage.removeItem('refreshToken'); },
  getCurrentUser: () => api.get('/users/me/'),
  updateProfile: (userData) => api.patch('/users/me/', userData),
  changePassword: (passwordData) => api.post('/users/change-password/', passwordData),
  getWallet: () => api.get('/users/wallet/'),
};

export const productsAPI = {
  getAll: (params) => api.get('/products/', { params }),
  getBySlug: (slug) => api.get(`/products/${slug}/`),
  create: (productData) => api.post('/products/', productData),
  update: (slug, productData) => api.patch(`/products/${slug}/`, productData),
  delete: (slug) => api.delete(`/products/${slug}/`),
  addReview: (slug, reviewData) => api.post(`/products/${slug}/add_review/`, reviewData),
};

export const cartAPI = {
  get: () => api.get('/cart/'),
  addItem: (productId, quantity = 1) => api.post('/cart/add_item/', { product_id: productId, quantity }),
  updateItem: (itemId, quantity) => api.post('/cart/update_item/', { item_id: itemId, quantity }),
  removeItem: (itemId) => api.post('/cart/remove_item/', { item_id: itemId }),
  clear: () => api.post('/cart/clear/'),
};

export const ordersAPI = {
  getAll: () => api.get('/orders/'),
  getById: (id) => api.get(`/orders/${id}/`),
  create: (orderData) => api.post('/orders/', orderData),
};

export const categoriesAPI = {
  getAll: () => api.get('/categories/'),
  getBySlug: (slug) => api.get(`/categories/${slug}/`),
};

export const sellersAPI = {
  getDashboard: (params = {}) => api.get('/sellers/profiles/dashboard/', { params }),
  getAnalytics: (days = 30) => api.get(`/sellers/profiles/analytics/?days=${days}`),
  getOrders: (params = {}) => api.get('/sellers/profiles/orders/', { params }),
  getOrderById: (orderId) => api.get(`/sellers/orders/${orderId}/`),
  cancelOrder: (orderId, reason) => api.post(`/sellers/orders/${orderId}/cancel_and_refund/`, { reason }),
  getProfile: () => api.get('/sellers/profiles/my_profile/'),
  createProfile: (profileData) => api.post('/sellers/profiles/', profileData),
  updateProfile: (profileData) => api.patch('/sellers/profiles/my_profile/', profileData),
  getPayouts: () => api.get('/sellers/payouts/'),
  requestPayout: (payoutData) => api.post('/sellers/payouts/request_payout/', payoutData),
};
```
- Each API group is a helper object with functions that call specific endpoints.
- Example: `productsAPI.getAll()` calls `GET /api/products/`.

**Kid summary:** The mailman service that attaches your ID token to messages, refreshes the token when it expires, and has easy-to-use helper functions for all types of API calls.

---

### Backend Files

---

#### **File: `backend/manage.py` — The Small Bell**

**What it does:** A helper to run commands like starting the server, migrating the database, creating users, etc.

```python
#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys

def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)

if __name__ == '__main__':
    main()
```

**Line-by-line:**

```python
#!/usr/bin/env python
```
- "Use Python to run this file."

```python
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
```
- "If nobody told me which settings to use, use `config.settings`."

```python
from django.core.management import execute_from_command_line
```
- Import Django's command executor (the bell ringer).

```python
execute_from_command_line(sys.argv)
```
- Run whatever command the person typed in the terminal (e.g., `python manage.py runserver`).

**Kid summary:** Small file that's like a bell—ring it and tell it what to do ("run server", "migrate", "create user").

---

#### **File: `backend/config/settings.py` — The House Rules**

**What it does:** Configuration file with secrets, database path, installed apps, middleware, and other settings.

**Important sections:**

```python
BASE_DIR = Path(__file__).resolve().parent.parent
```
- The root directory of the project.

```python
load_dotenv(dotenv_path=env_path)
SECRET_KEY = os.getenv('SECRET_KEY', 'django-insecure-...')
DEBUG = os.getenv('DEBUG', 'True') == 'True'
ALLOWED_HOSTS = os.getenv('ALLOWED_HOSTS', '*').split(',')
```
- Load secrets from `.env` file (not shown in code, kept safe).
- `SECRET_KEY` is the house's master key (keep secret!).
- `DEBUG=True` shows detailed errors during development.
- `ALLOWED_HOSTS` = which domains can talk to this server.

```python
INSTALLED_APPS = [
    'jazzmin',  # Pretty admin interface
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'rest_framework',  # API helper
    'rest_framework_simplejwt',  # Token helper
    'rest_framework_simplejwt.token_blacklist',  # Blacklist tokens
    'corsheaders',  # Allow cross-origin requests
    'drf_spectacular',  # API documentation
    'users.apps.UsersConfig',  # Our users app
    'products.apps.ProductsConfig',  # Our products app
    'orders.apps.OrdersConfig',  # Our orders app
    'sellers.apps.SellersConfig',  # Our sellers app
    'analytics.apps.AnalyticsConfig',  # Our analytics app
    'adminpanel.apps.AdminpanelConfig',  # Our admin app
]
```
- List of "teams" working in the kitchen.

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': os.getenv('DB_PATH', BASE_DIR / 'db.sqlite3'),
    }
}
```
- Use SQLite locally (the notebook file).

```python
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ),
    'DEFAULT_PERMISSION_CLASSES': (
        'rest_framework.permissions.IsAuthenticatedOrReadOnly',
    ),
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 20,
}
```
- API rules: use JWT tokens for authentication, everyone can read but only authenticated can write, paginate with 20 items per page.

```python
SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(minutes=60),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=7),
    'ROTATE_REFRESH_TOKENS': True,
    'BLACKLIST_AFTER_ROTATION': True,
    'AUTH_HEADER_TYPES': ('Bearer',),
}
```
- Token rules: access token lasts 60 minutes, refresh token lasts 7 days, rotate refresh tokens on use.

```python
CORS_ALLOWED_ORIGINS = os.getenv(
    'CORS_ALLOWED_ORIGINS',
    'http://localhost:3000,http://127.0.0.1:3000'
).split(',')
CORS_ALLOW_CREDENTIALS = True
CORS_ALLOW_ALL_ORIGINS = False
```
- Only frontend on `localhost:3000` can talk to the backend (security).

**Kid summary:** Settings file with rules about database, API behavior, security, and which apps are loaded.

---

#### **File: `backend/users/models.py` — The People Blueprint**

**What it does:** Defines what a User looks like and how to create users.

```python
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager
from django.db import models

class UserManager(BaseUserManager):
    """Custom user manager for e-commerce User model."""
    
    def create_user(self, email, username, password=None, **extra_fields):
        """Create and save a regular user."""
        if not email:
            raise ValueError('Users must have an email address')
        if not username:
            raise ValueError('Users must have a username')
        
        email = self.normalize_email(email)
        user = self.model(email=email, username=username, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user
    
    def create_superuser(self, email, username, password=None, **extra_fields):
        """Create and save a superuser."""
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)
        extra_fields.setdefault('role', 'admin')
        
        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')
        
        return self.create_user(email, username, password, **extra_fields)
```

**Line-by-line:**

- `create_user`: Factory to make regular users. Check email and username exist, encrypt password, save to database.
- `create_superuser`: Factory to make admin users with special powers. Force `is_staff` and `is_superuser` flags.

```python
class User(AbstractBaseUser, PermissionsMixin):
    ROLE_CHOICES = (
        ('buyer', 'Buyer'),
        ('seller', 'Seller'),
        ('admin', 'Admin'),
    )
    
    email = models.EmailField(unique=True)
    username = models.CharField(max_length=150, unique=True)
    first_name = models.CharField(max_length=150, blank=True)
    last_name = models.CharField(max_length=150, blank=True)
    
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='buyer')
    phone = models.CharField(max_length=20, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    
    wallet_balance = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    is_staff = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    is_superuser = models.BooleanField(default=False)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    objects = UserManager()
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']
    
    def __str__(self):
        return f"{self.email} ({self.role})"
    
    @property
    def is_seller(self):
        return self.role == 'seller'
    
    @property
    def is_buyer(self):
        return self.role == 'buyer'
```

**Fields:**
- `email`, `username` — identity (must be unique).
- `first_name`, `last_name` — personal info.
- `role` — buyer/seller/admin.
- `phone`, `address` — contact info.
- `wallet_balance` — money in user's account.
- `is_staff`, `is_active`, `is_superuser` — permission flags.
- `created_at`, `updated_at` — timestamps.

**Methods:**
- `__str__()` — when you print a user, show email and role.
- `is_seller` — shortcut property to check if seller.
- `is_buyer` — shortcut property to check if buyer.

**Kid summary:** User blueprint says: a user has email, username, name, role, phone, address, wallet money, and timestamps. There are shortcut checks like `is_seller` and `is_buyer`.

---

#### **File: `backend/products/models.py` — The Product Shelf**

**What it does:** Defines Product, Category, ProductImage, and ProductReview models.

```python
class Category(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='children')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
```
- Categories are like labels on boxes (e.g., "Toys", "Clothes").
- `parent` can point to another category (sub-categories).

```python
class Product(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    seller = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='products', limit_choices_to={'role': 'seller'})
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='products')
    
    name = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, unique=True, blank=True)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    discount_percentage = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    shipping_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    stock = models.PositiveIntegerField(default=0)
    sku = models.CharField(max_length=100, unique=True, blank=True)
    brand = models.CharField(max_length=100, blank=True)
    weight = models.DecimalField(max_digits=6, decimal_places=2, null=True, blank=True)
    tags = models.JSONField(default=list, blank=True)
    technical_specs = models.JSONField(default=dict, blank=True)
    refund_policy = models.TextField(blank=True, default="30-day money-back guarantee")
    image_url = models.URLField(max_length=500, blank=True)
    thumbnail_url = models.URLField(max_length=500, blank=True)
    is_active = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)
    deletion_requested = models.BooleanField(default=False)
    deletion_requested_at = models.DateTimeField(null=True, blank=True)
    average_rating = models.DecimalField(max_digits=3, decimal_places=2, default=0)
    review_count = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
```

**Fields:**
- `seller` — which seller owns this product.
- `category` — which category it belongs to.
- `name`, `description` — product info.
- `price`, `discount_percentage`, `shipping_fee` — pricing.
- `stock` — how many available.
- `sku` — product code (e.g., "PRD-20251115-A3F9K").
- `tags`, `technical_specs` — flexible JSON fields for extra data.
- `image_url`, `thumbnail_url` — pictures.
- `is_active`, `is_featured` — status flags.
- `average_rating`, `review_count` — review data.
- `created_at`, `updated_at` — timestamps.

**Methods:**
```python
def save(self, *args, **kwargs):
    if not self.slug:
        self.slug = self.generate_unique_slug()
    if not self.pk and not self.sku:
        self.sku = self.generate_sku()
    super().save(*args, **kwargs)

def generate_unique_slug(self):
    """Generate a unique slug from product name."""
    base_slug = slugify(self.name)
    slug = base_slug
    counter = 1
    while Product.objects.filter(slug=slug).exclude(pk=self.pk).exists():
        slug = f"{base_slug}-{counter}"
        counter += 1
    return slug

@staticmethod
def generate_sku():
    """Generate a unique SKU (Stock Keeping Unit)."""
    from datetime import datetime
    date_str = datetime.now().strftime('%Y%m%d')
    random_str = ''.join(random.choices(string.ascii_uppercase + string.digits, k=5))
    sku = f"PRD-{date_str}-{random_str}"
    while Product.objects.filter(sku=sku).exists():
        random_str = ''.join(random.choices(string.ascii_uppercase + string.digits, k=5))
        sku = f"PRD-{date_str}-{random_str}"
    return sku

@property
def in_stock(self):
    return self.stock > 0

@property
def discounted_price(self):
    if self.discount_percentage > 0:
        discount_amount = (self.price * self.discount_percentage) / 100
        return self.price - discount_amount
    return self.price

@property
def final_price(self):
    return self.discounted_price + self.shipping_fee
```

- `save()` — auto-generate slug and SKU on creation.
- `generate_unique_slug()` — make a URL-friendly name, ensuring uniqueness.
- `generate_sku()` — make a product code with date and random letters.
- `in_stock` — quick check if available.
- `discounted_price` — apply discount to price.
- `final_price` — price + shipping.

**Other models:**

```python
class ProductImage(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='images')
    image_url = models.URLField(max_length=500)
    alt_text = models.CharField(max_length=255, blank=True)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
```
- Extra images for a product (gallery).

```python
class ProductReview(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='reviews')
    rating = models.PositiveSmallIntegerField(choices=[(i, i) for i in range(1, 6)])
    title = models.CharField(max_length=200)
    comment = models.TextField()
    is_verified_purchase = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ['product', 'user']
```
- Reviews from customers. Each user can only review a product once (`unique_together`).

**Kid summary:** Product blueprint says: a product has a seller, category, name, description, price, discount, shipping, stock, SKU, images, status, ratings, and timestamps. There are helpers to auto-generate slug and SKU, and shortcut checks for stock and pricing.

---

## PART 8: STEP-BY-STEP: HOW TO RUN IT LOCALLY

### Backend (The Kitchen)

**On Windows PowerShell:**

```powershell
# Go to backend folder
cd d:\Amit\E-Commerce\backend

# Create virtual environment
python -m venv .venv

# Activate it
.\.venv\Scripts\Activate

# Install dependencies
pip install -r requirements.txt

# Create database and run migrations
python manage.py migrate

# Create superuser (admin account)
python manage.py createsuperuser --email admin@example.com --username admin

# Start the server
python manage.py runserver
```

- Backend will be at `http://127.0.0.1:8000/`
- Admin panel at `http://127.0.0.1:8000/admin/`

### Frontend (The Shop Window)

**On another PowerShell window:**

```powershell
# Go to frontend folder
cd d:\Amit\E-Commerce\frontend

# Install dependencies
npm install

# Create .env.local file with backend URL (optional but recommended)
# Add this line to .env.local:
# NEXT_PUBLIC_API_URL=http://localhost:8000

# Start development server
npm run dev
```

- Frontend will be at `http://localhost:3000/`

### Quick Test

1. Open `http://localhost:3000/` in browser — should show home page.
2. Click "Register" or "Sign Up" — create a buyer account.
3. Browse products on `/products`.
4. Add a product to cart — cart count should increase in navbar.
5. Go to cart page — should see items with quantities.
6. (Checkout not fully implemented, so stop here for testing).
7. To test as seller, create an account with `role: 'seller'` via Django admin or SQL.

---

## PART 9: WHAT TO TRY NEXT — A Checklist for Kids

- [ ] **Run backend server** (`python manage.py runserver`).
- [ ] **Run frontend server** (`npm run dev`).
- [ ] **Visit home page** (`localhost:3000`) — see featured products?
- [ ] **Click a product** — go to detail page?
- [ ] **Try login** — create an account, then log in?
- [ ] **Add to cart** — click "Add to Cart", does cart count increase?
- [ ] **Check Navbar** — does it show your avatar?
- [ ] **Open browser console** (F12) — any errors?
- [ ] **Check Network tab** — see API requests being made?
- [ ] **Test token refresh** — wait 1+ hours, make a request (should auto-refresh).
- [ ] **Try seller mode** — create a seller account, check navbar changes.
- [ ] **Write a review** — go to product detail, leave a review.

---

## SUMMARY

**The shop:**
- **Frontend** (Next.js + React) is the pretty window where shoppers see products, click buttons, and add to cart.
- **Backend** (Django) is the kitchen where workers process requests, check the database, and send replies.
- **Database** (SQLite) is the notebook where everything is remembered.
- **API** (REST with JWT) is the mailman who carries messages between front and back, with security tokens.

**Key files:**
- Frontend: `app/layout.js`, `app/page.js`, `components/Navbar.js`, `components/ProductCard.js`, `services/api.js`.
- Backend: `manage.py`, `config/settings.py`, `users/models.py`, `products/models.py`.

**How it works:**
1. Shopper opens website → frontend loads.
2. Frontend asks backend for products via mailman.
3. Backend checks database and replies with data.
4. Frontend draws pretty pictures with React.
5. Shopper clicks "Add to Cart" → frontend updates local chest and tells backend.
6. Backend saves to database.
7. Shopper sees instant UI update (from local chest) + confirmation (from backend reply).

**To run:**
- Backend: `python manage.py runserver` (from backend folder with venv activated).
- Frontend: `npm run dev` (from frontend folder).
- Visit `http://localhost:3000/` and start shopping!

---

**That's the whole project explained like you're 5! Happy coding! 🎉**

