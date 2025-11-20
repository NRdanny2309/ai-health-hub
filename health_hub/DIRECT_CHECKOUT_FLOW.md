# Direct Checkout Flow - Testing Guide

## Updated Flow (Simplified)

The flow has been updated to go directly from login to checkout, skipping the cart page entirely.

## Step-by-Step Flow

### 1. Start at Medicine Store
- URL: http://localhost:8000/medicine-store/
- Browse medicines
- Add items to cart using "Add" button
- See popup confirmation for each item
- Cart count badge updates

### 2. Click Cart Button
- Click the "Cart" button in the top right
- **If NOT logged in:**
  - Redirects to login page
  - Checkout URL stored for redirect
- **If logged in:**
  - Goes directly to checkout page

### 3. Login (if needed)
- Enter any username and password
- Click "Login"
- See success popup
- **Automatically redirects to CHECKOUT page** (not cart, not medicine store)

### 4. Checkout Page
You should now see:
- **Left Side:** Customer form with:
  - Full Name
  - Phone Number
  - Shipping Address
  - Payment Method selection (Card/UPI/Cash)
  - Payment details form (changes based on selection)
  - "Place Order" button

- **Right Side:** Order Summary with:
  - All cart items
  - Subtotal
  - Shipping (₹50)
  - Total amount

### 5. Fill Checkout Form
**Customer Details:**
```
Full Name: John Doe
Phone: 9876543210
Address: 123 Main Street, City, State - 123456
```

**Payment Method Options:**

**Option 1: Card**
```
Card Number: 1234 5678 9012 3456
Expiry: 12/25
CVV: 123
Cardholder: John Doe
```

**Option 2: UPI**
```
UPI ID: 9876543210@paytm
```

**Option 3: Cash on Delivery**
- No additional fields
- Just select and proceed

### 6. Place Order
- Click "Place Order" button
- See success popup with:
  - Order Number (auto-generated)
  - Customer Name
  - Number of items
  - Payment Method
  - Total Amount
  - Delivery estimate
- Cart automatically cleared
- Redirected to medicine store

## Quick Test (5 minutes)

1. **Clear Storage** (F12 > Application > Clear Storage)
2. **Go to Medicine Store**: http://localhost:8000/medicine-store/
3. **Add 2-3 items** to cart
4. **Click Cart button** → Should redirect to login
5. **Login** with any credentials → Should see success popup
6. **Should land on Checkout page** (not cart!)
7. **Fill form** with any details
8. **Select payment method** (try switching between them)
9. **Click Place Order** → Should see detailed success popup
10. **Verify** cart is cleared and you're back at medicine store

## Troubleshooting

### Cart button redirects to login repeatedly
- Clear browser storage
- Make sure you're clicking "Login" button after entering credentials
- Check browser console (F12) for errors

### Checkout page redirects to medicine store
- This means cart is empty
- Add items to cart first
- Don't refresh the checkout page (cart data is in localStorage)

### Login doesn't redirect to checkout
- Check that you're clicking the cart button BEFORE logging in
- The return URL is stored when you click cart while not logged in
- If you go directly to login, it will redirect to medicine store

## Routes Verification

```
Medicine Store: /medicine-store/
Login: /auth/login/
Register: /auth/register/
Checkout: /medicine-store/checkout/
Cart: /medicine-store/cart/ (not used in this flow)
```

## Flow Diagram

```
Medicine Store
    ↓ (add items)
Cart Button Click
    ↓
Is Logged In?
    ├─ NO → Login Page → Success → CHECKOUT PAGE
    └─ YES → CHECKOUT PAGE
         ↓
    Fill Form
         ↓
    Place Order
         ↓
    Success Popup
         ↓
    Medicine Store (cart cleared)
```

## Key Changes

✅ Cart button now goes directly to checkout (not cart page)
✅ Login redirects to checkout (not medicine store)
✅ Checkout page checks login status
✅ Checkout page checks cart has items
✅ Success popup shows full order details
✅ Cart cleared after successful order
