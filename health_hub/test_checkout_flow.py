import requests
from bs4 import BeautifulSoup

print("Testing Checkout Flow...")
print("=" * 50)

# Test 1: Check if checkout page loads
print("\n1. Testing checkout page...")
response = requests.get('http://localhost:8000/store/checkout/')
print(f"   Status: {response.status_code}")

if response.status_code == 200:
    soup = BeautifulSoup(response.content, 'html.parser')
    
    # Check for form
    form = soup.find('form', {'id': 'checkoutForm'})
    print(f"   Form found: {form is not None}")
    
    # Check for Place Order button
    button = soup.find('button', string=lambda text: 'Place Order' in text if text else False)
    print(f"   Place Order button found: {button is not None}")
    if button:
        print(f"   Button type: {button.get('type')}")
        print(f"   Button onclick: {button.get('onclick')}")
    
    # Check for SweetAlert2
    scripts = soup.find_all('script')
    has_swal = any('sweetalert2' in str(script) for script in scripts)
    print(f"   SweetAlert2 loaded: {has_swal}")
    
    # Check for placeOrder function
    has_place_order = any('placeOrder' in str(script) for script in scripts)
    print(f"   placeOrder function defined: {has_place_order}")
    
    print("\n✓ Checkout page is accessible")
else:
    print(f"\n✗ Checkout page failed: {response.status_code}")

print("\n" + "=" * 50)
print("Test complete!")
