# AI Assisted Health Hub

A comprehensive Django-based healthcare platform featuring AI-powered symptom checking, medical report analysis, and an online medicine store with integrated payment processing.

## Features

### 🤖 AI-Powered Tools
- **Symptom Checker**: Analyze symptoms and get AI-powered health recommendations
- **Report Analyzer**: Upload medical reports (PDF, images) for automated analysis
- **Smart Recommendations**: Get personalized health advice based on your data

### 💊 Medicine Store
- Browse and search medicines by category
- Shopping cart functionality
- Secure checkout with integrated payment processing
- Order history and tracking

### 🔐 User Management
- Secure registration and authentication
- User profiles and history
- Protected routes and data privacy

### 💳 Payment System
- Mock payment processing for testing
- Deterministic payment behavior (for predictable testing)
- Transaction tracking and receipts
- Multiple payment methods (Card, UPI, Net Banking)

## Quick Start

### Prerequisites

- Python 3.11+
- pip
- Virtual environment (recommended)
- Tesseract OCR (for report analysis)

### Installation

```bash
# 1. Clone the repository
git clone <repository-url>
cd health_hub

# 2. Create and activate virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Set up environment variables
cp .env.example .env
# Edit .env with your configuration

# 5. Run migrations
python manage.py migrate

# 6. Load sample data
python manage.py load_sample_data

# 7. Run development server
python manage.py runserver
```

### Access the Application

- **Home**: http://127.0.0.1:8000/
- **Login**: http://127.0.0.1:8000/auth/login/
- **Register**: http://127.0.0.1:8000/auth/register/
- **Medicine Store**: http://127.0.0.1:8000/store/
- **Symptom Checker**: http://127.0.0.1:8000/symptoms/
- **Report Analyzer**: http://127.0.0.1:8000/reports/
- **Admin**: http://127.0.0.1:8000/admin/

### Test Credentials

```
Username: demo
Password: demo1234

Username: testuser
Password: testpass123
```

## Testing

### Run Automated Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=. --cov-report=html

# Run specific test file
pytest payments/tests.py

# Run with verbose output
pytest -v
```

### Code Quality

```bash
# Check code style
flake8 .

# Format code
black .

# Check formatting
black --check .
```

### Manual Testing

See [TESTING.md](TESTING.md) for comprehensive manual testing guide.

## Docker Deployment

### Using Docker Compose

```bash
# Build and start services
docker-compose up --build

# Run migrations
docker-compose exec web python manage.py migrate

# Load sample data
docker-compose exec web python manage.py load_sample_data

# Create superuser
docker-compose exec web python manage.py createsuperuser
```

### Using Docker Only

```bash
# Build image
docker build -t health-hub .

# Run container
docker run -p 8000:8000 \
  -e SECRET_KEY=your-secret-key \
  -e DEBUG=False \
  health-hub
```

## Project Structure

```
health_hub/
├── authentication/          # User authentication app
├── symptom_checker/         # AI symptom analysis
├── report_analyzer/         # Medical report analysis
├── medicine_store/          # E-commerce functionality
├── payments/                # Payment processing
├── templates/               # HTML templates
├── static/                  # Static files (CSS, JS, images)
├── media/                   # User-uploaded files
├── health_hub/              # Project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── tests/                   # Test files
├── .github/workflows/       # CI/CD pipelines
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── pytest.ini
├── .env.example
└── README.md
```

## Configuration

### Environment Variables

Key environment variables (see `.env.example` for complete list):

```bash
# Django
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost

# Database
DATABASE_URL=sqlite:///db.sqlite3
# For PostgreSQL: postgresql://user:password@localhost:5432/health_hub

# Security (Production)
SECURE_SSL_REDIRECT=False
SESSION_COOKIE_SECURE=False
CSRF_COOKIE_SECURE=False

# Payment
STRIPE_PUBLISHABLE_KEY=pk_test_mock_key
STRIPE_SECRET_KEY=sk_test_mock_key
```

### Database

**Development**: SQLite (default)
**Production**: PostgreSQL (recommended)

To use PostgreSQL:
```bash
DATABASE_URL=postgresql://user:password@localhost:5432/health_hub
```

## API Endpoints

### Authentication
- `POST /auth/register/` - Register new user
- `POST /auth/login/` - Login
- `GET /auth/logout/` - Logout

### Payments
- `POST /payments/mock-pay/` - Process mock payment
- `GET /payments/status/<txn_id>/` - Get payment status

### Medicine Store
- `GET /store/` - Browse medicines
- `POST /store/add-to-cart/` - Add item to cart
- `GET /store/cart/` - View cart
- `GET /store/checkout/` - Checkout page
- `POST /store/checkout/` - Process order

### Reports
- `GET /reports/` - Report analyzer page
- `POST /reports/` - Upload and analyze report

### Symptoms
- `GET /symptoms/` - Symptom checker page
- `POST /symptoms/` - Check symptoms

## Payment Testing

The mock payment system uses deterministic behavior for testing:

### Success Scenarios
Use card numbers ending in **even** digits:
- `1234 5678 9012 3456` ✅ Success
- `4242 4242 4242 4242` ✅ Success

### Failure Scenarios
Use card numbers ending in **odd** digits:
- `1234 5678 9012 3455` ❌ Failure
- `4242 4242 4242 4241` ❌ Failure

### Test Amounts
- `₹100.00` (last cent digit 0 = even) → Success
- `₹100.01` (last cent digit 1 = odd) → Failure

## Development

### Adding New Features

1. Create feature branch
2. Implement feature with tests
3. Run tests: `pytest`
4. Check code quality: `flake8 .` and `black .`
5. Update documentation
6. Submit pull request

### Running Development Server

```bash
python manage.py runserver
```

### Creating Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Creating Superuser

```bash
python manage.py createsuperuser
```

## Production Deployment

### Pre-Deployment Checklist

- [ ] Set `DEBUG=False`
- [ ] Set strong `SECRET_KEY`
- [ ] Configure `ALLOWED_HOSTS`
- [ ] Use PostgreSQL database
- [ ] Enable security settings (SSL, HSTS, secure cookies)
- [ ] Run `collectstatic`
- [ ] Set up SSL certificate
- [ ] Configure error monitoring (Sentry)
- [ ] Set up backups
- [ ] Configure email backend

### Deployment Commands

```bash
# Collect static files
python manage.py collectstatic --noinput

# Run migrations
python manage.py migrate

# Start with Gunicorn
gunicorn --bind 0.0.0.0:8000 --workers 4 health_hub.wsgi:application
```

## CI/CD

GitHub Actions workflow automatically:
- Runs tests on every PR
- Checks code quality (flake8, black)
- Generates coverage reports
- Tests against PostgreSQL

## Security

- CSRF protection on all forms
- Secure session cookies (HttpOnly, SameSite)
- Password hashing (Django default)
- Input validation and sanitization
- File upload restrictions
- Rate limiting capability
- SQL injection protection (Django ORM)
- XSS protection (Django templates)

## Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## Documentation

- [TESTING.md](TESTING.md) - Comprehensive testing guide
- [CHANGELOG.md](CHANGELOG.md) - Detailed changelog
- [PR_SUMMARY.md](PR_SUMMARY.md) - Pull request summary
- `.env.example` - Environment configuration

## Troubleshooting

### Common Issues

**Server won't start**
- Check `.env` file exists
- Verify database connection
- Run `python manage.py check`

**Tests failing**
- Run `python manage.py migrate`
- Check database permissions
- Verify all dependencies installed

**Payment not working**
- Verify payments app in INSTALLED_APPS
- Check URL configuration
- Verify CSRF token in forms

See [TESTING.md](TESTING.md) for more troubleshooting tips.

## License

[Your License Here]

## Support

For issues and questions:
- Check documentation
- Review [TESTING.md](TESTING.md)
- Check server logs in `logs/django.log`
- Open an issue on GitHub

## Acknowledgments

- Django framework
- Bootstrap 5 for UI
- TensorFlow for ML models
- Tesseract OCR for text extraction

---

**Version**: 1.0  
**Status**: Production Ready ✅  
**Last Updated**: 2025-11-17
