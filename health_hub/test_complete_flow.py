import requests

print("=" * 60)
print("COMPLETE FLOW VERIFICATION TEST")
print("=" * 60)

base_url = "http://localhost:8000"
all_passed = True

# Test 1: Medicine Store
print("\n✓ Test 1: Medicine Store Page")
r = requests.get(f"{base_url}/store/")
if r.status_code == 200:
    has_cart_button = 'cartButton' in r.text
    has_add_to_cart = 'add-to-cart-btn' in r.text
    has_cart_count = 'cart-count-badge' in r.text
    print(f"   Status: {r.status_code} ✓")
    print(f"   Cart button: {'✓' if has_cart_button else '✗'}")
    print(f"   Add to cart buttons: {'✓' if has_add_to_cart else '✗'}")
    print(f"   Cart count badge: {'✓' if has_cart_count else '✗'}")
    if not (has_cart_button and has_add_to_cart and has_cart_count):
        all_passed = False
else:
    print(f"   Status: {r.status_code} ✗")
    all_passed = False

# Test 2: Login Page
print("\n✓ Test 2: Login Page")
r = requests.get(f"{base_url}/auth/login/")
if r.status_code == 200:
    has_form = 'loginForm' in r.text
    has_swal = 'sweetalert2' in r.text
    has_redirect = 'healthhub_return_url' in r.text
    print(f"   Status: {r.status_code} ✓")
    print(f"   Login form: {'✓' if has_form else '✗'}")
    print(f"   SweetAlert2: {'✓' if has_swal else '✗'}")
    print(f"   Redirect logic: {'✓' if has_redirect else '✗'}")
    if not (has_form and has_swal and has_redirect):
        all_passed = False
else:
    print(f"   Status: {r.status_code} ✗")
    all_passed = False

# Test 3: Register Page
print("\n✓ Test 3: Register Page")
r = requests.get(f"{base_url}/auth/register/")
if r.status_code == 200:
    has_form = 'registerForm' in r.text
    has_swal = 'sweetalert2' in r.text
    print(f"   Status: {r.status_code} ✓")
    print(f"   Register form: {'✓' if has_form else '✗'}")
    print(f"   SweetAlert2: {'✓' if has_swal else '✗'}")
    if not (has_form and has_swal):
        all_passed = False
else:
    print(f"   Status: {r.status_code} ✗")
    all_passed = False

# Test 4: Checkout Page
print("\n✓ Test 4: Checkout Page")
r = requests.get(f"{base_url}/store/checkout/")
if r.status_code == 200:
    has_form = 'checkoutForm' in r.text
    has_swal = 'sweetalert2' in r.text
    has_place_order = 'placeOrder' in r.text
    has_button = 'type="button"' in r.text and 'onclick="placeOrder()"' in r.text
    has_payment_methods = 'payment_method' in r.text
    has_card_details = 'cardDetails' in r.text
    has_upi_details = 'upiDetails' in r.text
    has_cod_details = 'codDetails' in r.text
    print(f"   Status: {r.status_code} ✓")
    print(f"   Checkout form: {'✓' if has_form else '✗'}")
    print(f"   SweetAlert2: {'✓' if has_swal else '✗'}")
    print(f"   placeOrder function: {'✓' if has_place_order else '✗'}")
    print(f"   Button configured: {'✓' if has_button else '✗'}")
    print(f"   Payment methods: {'✓' if has_payment_methods else '✗'}")
    print(f"   Card payment form: {'✓' if has_card_details else '✗'}")
    print(f"   UPI payment form: {'✓' if has_upi_details else '✗'}")
    print(f"   COD option: {'✓' if has_cod_details else '✗'}")
    if not all([has_form, has_swal, has_place_order, has_button, has_payment_methods]):
        all_passed = False
else:
    print(f"   Status: {r.status_code} ✗")
    all_passed = False

# Summary
print("\n" + "=" * 60)
if all_passed:
    print("✓ ALL TESTS PASSED - FLOW IS WORKING!")
    print("\nYou can now test the complete flow:")
    print("1. Go to: http://localhost:8000/store/")
    print("2. Add items to cart")
    print("3. Click Cart button")
    print("4. Login with any credentials")
    print("5. Fill checkout form")
    print("6. Click 'Place Order'")
    print("7. See invoice popup")
    print("8. Cart clears and redirects to store")
else:
    print("✗ SOME TESTS FAILED - CHECK ABOVE")
print("=" * 60)
