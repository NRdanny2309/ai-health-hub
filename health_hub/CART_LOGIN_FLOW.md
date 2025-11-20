# Cart Login Flow - Frontend Implementation

## Overview
The cart button now checks if the user is logged in before allowing access to the cart page. If not logged in, it redirects to the login page and then back to the cart after successful login.

## How It Works

### 1. Cart Button Click (Medicine Store)
- When you click the cart button on the medicine store page
- JavaScript checks if `healthhub_logged_in` is set in localStorage
- If NOT logged in:
  - Stores the cart URL in sessionStorage as `healthhub_return_url`
  - Redirects to the login page
- If logged in:
  - Proceeds to cart page normally

### 2. Login Page
- User enters credentials and clicks "Login"
- JavaScript:
  - Sets `healthhub_logged_in = 'true'` in localStorage
  - Sets `healthhub_username` in localStorage
  - Checks for `healthhub_return_url` in sessionStorage
  - If return URL exists, redirects there (cart page)
  - Otherwise, redirects to medicine store
  - Clears the return URL from sessionStorage

### 3. Register Page
- Same flow as login page
- After successful registration, redirects to the stored return URL or medicine store

## Testing the Flow

1. **Start at Medicine Store** (not logged in)
   - Go to: http://localhost:8000/medicine-store/
   - Add some items to cart
   - Click the "Cart" button in the top right

2. **Redirected to Login**
   - You'll be redirected to the login page
   - Enter any username and password (no validation)
   - Click "Login"

3. **Success Popup**
   - You'll see a success popup: "Welcome back, [username]!"
   - After 2 seconds, automatically redirects to the cart page

4. **View Cart**
   - You're now on the cart page with your items
   - Can proceed to checkout

## Frontend Storage

### localStorage
- `healthhub_logged_in`: 'true' when logged in
- `healthhub_username`: The username entered
- `healthhub_cart`: Array of cart items

### sessionStorage
- `healthhub_return_url`: Temporary storage for redirect destination
- Cleared after successful login/register

## No Backend Validation
- This is a frontend-only implementation
- No actual authentication happens
- Works purely with browser storage
- Perfect for demo/prototype purposes
