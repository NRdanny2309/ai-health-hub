# Testing Guide for AI Assisted Health Hub

This document provides comprehensive testing instructions for all features of the Health Hub application.

## Table of Contents
1. [Setup](#setup)
2. [Automated Tests](#automated-tests)
3. [Manual Testing](#manual-testing)
4. [Test Scenarios](#test-scenarios)

---

## Setup

### Prerequisites
- Python 3.11+
- PostgreSQL (for production testing) or SQLite (for local dev)
- Tesseract OCR installed

### Local Setup Steps

```bash
# 1. Create and activate virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Copy environment file
cp .env.example .env

# 4. Edit .env file with your settings
# Set SECRET_KEY, DATABASE_URL, etc.

# 5. Run migrations
python manage.py migrate

# 6. Load sample data
python manage.py load_sample_data

# 7. Run development server
python manage.py runserver
```

---

## Automated Tests

### Running All Tests

```bash
# Run all tests with coverage
pytest

# Run with verbose output
pytest -v

# Run specific test file
pytest payments/tests.py

# Run specific test class
pytest payments/tests.py::TestMockPaymentView

# Run specific test
pytest payments/tests.py::TestMockPaymentView::test_payment_success_even_amount
```

### Running Tests by Marker

```bash
# Run only unit tests
pytest -m unit

# Run only integration tests
pytest -m integration

# Skip slow tests
pytest -m "not slow"
```

### Code Quality Checks

```bash
# Run flake8
flake8 .

# Run black (code formatter)
black --check .

# Auto-format code
black .
```

---

## Manual Testing

### Manual Verification Checklist

#### 1. Environment Setup ✓
- [ ] `.env` file created from `.env.example`
- [ ] `SECRET_KEY` set to a secure value
- [ ] `DATABASE_URL` configured correctly
- [ ] Migrations applied successfully
- [ ] Sample data loaded

#### 2. Authentication Tests ✓

**Register New User**
1. Navigate to http://127.0.0.1:8000/auth/register/
2. Fill in the form:
   - First Name: John
   - Last Name: Doe
   - Username: johndoe
   - Email: john@example.com
   - Password: securepass123
   - Confirm Password: securepass123
3. Click "Create Account"
4. **Expected**: Success message, auto-login, redirect to home
5. **Verify**: User appears in navigation bar

**Login with Demo Account**
1. Navigate to http://127.0.0.1:8000/auth/login/
2. Enter credentials:
   - Username: `demo`
   - Password: `demo1234`
3. Click "Login"
4. **Expected**: Success message "Welcome back, demo!", redirect to home
5. **Verify**: "Logout" button visible in navigation

**Login with Invalid Credentials**
1. Navigate to http://127.0.0.1:8000/auth/login/
2. Enter wrong password
3. **Expected**: Error message displayed, no redirect
4. **Verify**: User not logged in

**Logout**
1. While logged in, click "Logout" or visit http://127.0.0.1:8000/auth/logout/
2. **Expected**: Success message "Goodbye, [username]!", redirect to home
3. **Verify**: "Login" button visible in navigation

#### 3. Report Analyzer Tests ✓

**Upload Valid Report (Authenticated)**
1. Login first
2. Navigate to http://127.0.0.1:8000/reports/
3. Click "Choose File" and select a medical report (PDF, JPG, or PNG)
4. Click "Analyze Report with AI"
5. **Expected**: 
   - Processing indicator
   - Analysis results displayed with:
     - Report type
     - Urgency level
     - Key findings
     - Recommendations
   - Success message
6. **Verify**: Report saved in history (if authenticated)

**Upload Invalid File Type**
1. Navigate to http://127.0.0.1:8000/reports/
2. Try to upload a .txt or .docx file
3. **Expected**: Error message "File type not supported"
4. **Verify**: No analysis performed

**Upload File Too Large**
1. Try to upload a file > 10MB
2. **Expected**: Error message "File size too large"
3. **Verify**: Upload rejected

**Upload Without File**
1. Click "Analyze" without selecting a file
2. **Expected**: Error message "Please select a file"
3. **Verify**: Form validation works

#### 4. Medicine Store Tests ✓

**Browse Medicines**
1. Navigate to http://127.0.0.1:8000/store/
2. **Expected**: List of medicines with prices, descriptions
3. **Verify**: 
   - All medicines display correctly
   - Categories filter works
   - Search functionality works

**Add to Cart (Requires Login)**
1. Login first
2. Browse medicines
3. Select quantity and click "Add to Cart"
4. **Expected**: Success message, cart count updates
5. **Verify**: Item appears in cart

**View Cart**
1. Navigate to http://127.0.0.1:8000/store/cart/
2. **Expected**: Cart items listed with quantities and prices
3. **Verify**: 
   - Total calculated correctly
   - Update quantity works
   - Remove item works

**Update Cart Quantity**
1. In cart, change quantity
2. Click "Update"
3. **Expected**: Quantity updated, total recalculated
4. **Verify**: Changes persist

**Remove from Cart**
1. In cart, click "Remove" on an item
2. **Expected**: Item removed, total updated
3. **Verify**: Item no longer in cart

#### 5. Checkout & Payment Tests ✓

**Checkout Flow**
1. Add items to cart
2. Navigate to http://127.0.0.1:8000/store/checkout/
3. Fill in shipping address
4. Select payment method (Card)
5. Enter card details:
   - Card Number: `1234 5678 9012 3456` (even last digit → success)
   - Expiry: `12/25`
   - CVV: `123`
6. Check "Terms and Conditions"
7. Click "Place Order & Pay"
8. **Expected**:
   - Processing modal appears
   - Payment success message
   - Transaction ID displayed
   - Redirect to order confirmation
9. **Verify**:
   - Order created in database
   - Payment record created
   - Cart cleared
   - Stock updated

**Payment Success (Even Amount)**
1. Use card ending in even digit (e.g., `1234`)
2. **Expected**: Payment succeeds
3. **Verify**: 
   - Payment status = 'paid'
   - Order status = 'processing'
   - Transaction ID generated

**Payment Failure (Odd Amount)**
1. Use card ending in odd digit (e.g., `1235`)
2. **Expected**: Payment fails with error message
3. **Verify**:
   - Payment status = 'failed'
   - Error message displayed
   - Order not completed

**Checkout Without Login**
1. Logout
2. Try to access http://127.0.0.1:8000/store/checkout/
3. **Expected**: Redirect to login page
4. **Verify**: Protected route works

**Empty Cart Checkout**
1. Clear cart
2. Try to access checkout
3. **Expected**: Error message, redirect to cart
4. **Verify**: Cannot checkout with empty cart

#### 6. Order History Tests ✓

**View Order History**
1. Login
2. Navigate to http://127.0.0.1:8000/store/orders/
3. **Expected**: List of past orders
4. **Verify**:
   - Orders sorted by date (newest first)
   - Order details visible
   - Status displayed correctly

**View Order Details**
1. Click on an order
2. **Expected**: Order confirmation page with:
   - Order number
   - Items ordered
   - Total amount
   - Shipping address
   - Payment status
3. **Verify**: All information correct

#### 7. Symptom Checker Tests ✓

**Check Symptoms**
1. Navigate to http://127.0.0.1:8000/symptoms/
2. Enter symptoms (e.g., "fever, headache, cough")
3. Click "Check Symptoms"
4. **Expected**:
   - AI analysis displayed
   - Possible conditions listed
   - Recommendations provided
   - Disclaimer shown
5. **Verify**: Results make sense

**Symptom History (Authenticated)**
1. Login
2. Check symptoms
3. **Expected**: Symptom check saved to history
4. **Verify**: Can view past symptom checks

---

## Test Scenarios

### Scenario 1: New User Complete Flow

1. Register new account
2. Login
3. Browse medicines
4. Add 3 items to cart
5. Update quantities
6. Proceed to checkout
7. Complete payment (use even card number)
8. View order confirmation
9. Check order history
10. Logout

**Expected**: All steps complete successfully

### Scenario 2: Report Analysis Flow

1. Login
2. Upload blood test report (PDF)
3. View analysis results
4. Upload X-ray image (JPG)
5. View analysis results
6. Check report history
7. Logout

**Expected**: Both reports analyzed and saved

### Scenario 3: Payment Testing

**Test Case 1: Successful Payment**
- Amount: ₹100.00 (even)
- Expected: Success

**Test Case 2: Failed Payment**
- Amount: ₹100.01 (odd)
- Expected: Failure

**Test Case 3: Different Payment Methods**
- Test with: Card, UPI, Net Banking
- Expected: All methods work

### Scenario 4: Error Handling

1. Try to access protected pages without login
2. Try to upload invalid file types
3. Try to checkout with empty cart
4. Try to pay with invalid amount
5. Try to register with existing username

**Expected**: Appropriate error messages for all cases

---

## Test Data

### Test Users

| Username | Password | Purpose |
|----------|----------|---------|
| demo | demo1234 | Demo account |
| testuser | testpass123 | Testing account |

### Test Cards

| Card Number | Last Digit | Expected Result |
|-------------|------------|-----------------|
| 1234 5678 9012 3456 | 6 (even) | Success |
| 1234 5678 9012 3455 | 5 (odd) | Failure |
| 4242 4242 4242 4242 | 2 (even) | Success |
| 4242 4242 4242 4241 | 1 (odd) | Failure |

### Test Amounts

| Amount | Last Cent Digit | Expected Result |
|--------|-----------------|-----------------|
| ₹100.00 | 0 (even) | Success |
| ₹100.01 | 1 (odd) | Failure |
| ₹250.50 | 0 (even) | Success |
| ₹250.51 | 1 (odd) | Failure |

---

## Troubleshooting

### Tests Failing

1. **Database errors**: Run `python manage.py migrate`
2. **Import errors**: Ensure all dependencies installed
3. **Permission errors**: Check file permissions
4. **Port conflicts**: Ensure port 8000 is available

### Server Not Starting

1. Check `.env` file exists and is valid
2. Verify database connection
3. Check for syntax errors: `python manage.py check`
4. View logs in `logs/django.log`

### Payment Not Working

1. Verify payments app in INSTALLED_APPS
2. Check URL configuration
3. Verify CSRF token in forms
4. Check browser console for JavaScript errors

---

## Success Criteria

All tests pass when:

- [ ] All automated tests pass (`pytest`)
- [ ] Code quality checks pass (`flake8`)
- [ ] All manual test scenarios complete successfully
- [ ] No errors in server logs
- [ ] All features work as expected
- [ ] Error handling works correctly
- [ ] Security measures in place (CSRF, authentication, etc.)

---

## Next Steps After Testing

1. Review test coverage report
2. Fix any failing tests
3. Document any issues found
4. Update this guide with new test cases
5. Prepare for deployment

---

**Last Updated**: 2025-11-17
**Version**: 1.0
