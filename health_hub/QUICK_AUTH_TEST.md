# 🚀 Quick Authentication Test

## Test Now!

### Option 1: Interactive Test Page
```
http://127.0.0.1:8000/test-auth/
```
Click buttons to test each feature with a checklist.

### Option 2: Direct Testing

**Login:**
```
URL: http://127.0.0.1:8000/auth/login/
Username: demo
Password: demo1234
```

**Register:**
```
URL: http://127.0.0.1:8000/auth/register/
Fill in the form with your details
```

**Logout:**
```
URL: http://127.0.0.1:8000/auth/logout/
(Must be logged in first)
```

## ✅ What to Check

1. Pages load without errors
2. Forms are styled and look good
3. Login with demo account works
4. Registration creates new account
5. Error messages show for invalid input
6. Success messages show after actions
7. Logout works and redirects home

## 🎯 Expected Results

- **Login Success:** "Welcome back, demo!" → Redirects to home
- **Register Success:** "Welcome to Health Hub, [name]!" → Auto-login → Home
- **Logout Success:** "Goodbye, [name]!" → Redirects to home
- **Login Error:** "Invalid username or password"
- **Register Error:** Shows specific field errors

## 🔧 Quick Fix Commands

If something doesn't work:

```bash
# Recreate demo user
python create_demo_user.py

# Check system
python test_auth_simple.py

# Restart server
# Stop with Ctrl+C, then:
python manage.py runserver
```

---

**Status: ✅ READY TO TEST**
