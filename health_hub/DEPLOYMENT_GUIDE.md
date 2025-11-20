# Deployment Guide

This guide provides step-by-step instructions for deploying the AI Assisted Health Hub to production.

## Table of Contents

1. [Prerequisites](#prerequisites)
2. [Environment Setup](#environment-setup)
3. [Database Configuration](#database-configuration)
4. [Static Files](#static-files)
5. [Security Configuration](#security-configuration)
6. [Deployment Options](#deployment-options)
7. [Post-Deployment](#post-deployment)
8. [Monitoring](#monitoring)
9. [Backup Strategy](#backup-strategy)

---

## Prerequisites

### System Requirements

- Python 3.11+
- PostgreSQL 15+ (recommended for production)
- Nginx or Apache (for serving static files)
- SSL certificate
- 2GB+ RAM
- 10GB+ disk space

### Software Dependencies

```bash
# Install system packages (Ubuntu/Debian)
sudo apt-get update
sudo apt-get install -y \
    python3.11 \
    python3.11-venv \
    python3-pip \
    postgresql \
    postgresql-contrib \
    nginx \
    tesseract-ocr \
    libpq-dev

# Install system packages (CentOS/RHEL)
sudo yum install -y \
    python311 \
    python311-pip \
    postgresql-server \
    postgresql-contrib \
    nginx \
    tesseract \
    postgresql-devel
```

---

## Environment Setup

### 1. Create Application User

```bash
# Create dedicated user for the application
sudo useradd -m -s /bin/bash healthhub
sudo su - healthhub
```

### 2. Clone Repository

```bash
cd /home/healthhub
git clone <repository-url> health_hub
cd health_hub
```

### 3. Create Virtual Environment

```bash
python3.11 -m venv .venv
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 5. Configure Environment Variables

```bash
cp .env.example .env
nano .env
```

**Production `.env` configuration:**

```bash
# Django Settings
SECRET_KEY=<generate-strong-secret-key>
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com

# Database
DATABASE_URL=postgresql://healthhub_user:strong_password@localhost:5432/healthhub_db

# Security
SECURE_SSL_REDIRECT=True
SESSION_COOKIE_SECURE=True
CSRF_COOKIE_SECURE=True
SECURE_HSTS_SECONDS=31536000
SECURE_HSTS_INCLUDE_SUBDOMAINS=True
SECURE_HSTS_PRELOAD=True

# Static & Media
STATIC_ROOT=/home/healthhub/health_hub/staticfiles
MEDIA_ROOT=/home/healthhub/health_hub/media

# Email (configure your SMTP)
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password

# Optional: Error Tracking
SENTRY_DSN=https://your-sentry-dsn@sentry.io/project-id
```

### Generate Secret Key

```python
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

---

## Database Configuration

### 1. Create PostgreSQL Database

```bash
# Switch to postgres user
sudo su - postgres

# Create database and user
psql
```

```sql
CREATE DATABASE healthhub_db;
CREATE USER healthhub_user WITH PASSWORD 'strong_password';
ALTER ROLE healthhub_user SET client_encoding TO 'utf8';
ALTER ROLE healthhub_user SET default_transaction_isolation TO 'read committed';
ALTER ROLE healthhub_user SET timezone TO 'UTC';
GRANT ALL PRIVILEGES ON DATABASE healthhub_db TO healthhub_user;
\q
```

```bash
exit  # Exit postgres user
```

### 2. Run Migrations

```bash
python manage.py migrate
```

### 3. Create Superuser

```bash
python manage.py createsuperuser
```

### 4. Load Sample Data (Optional)

```bash
python manage.py load_sample_data
```

---

## Static Files

### 1. Collect Static Files

```bash
python manage.py collectstatic --noinput
```

### 2. Configure Nginx

Create `/etc/nginx/sites-available/healthhub`:

```nginx
upstream healthhub {
    server 127.0.0.1:8000;
}

server {
    listen 80;
    server_name yourdomain.com www.yourdomain.com;
    
    # Redirect HTTP to HTTPS
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name yourdomain.com www.yourdomain.com;
    
    # SSL Configuration
    ssl_certificate /etc/letsencrypt/live/yourdomain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/yourdomain.com/privkey.pem;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers HIGH:!aNULL:!MD5;
    
    # Security Headers
    add_header Strict-Transport-Security "max-age=31536000; includeSubDomains; preload" always;
    add_header X-Frame-Options "DENY" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header X-XSS-Protection "1; mode=block" always;
    
    # Logs
    access_log /var/log/nginx/healthhub_access.log;
    error_log /var/log/nginx/healthhub_error.log;
    
    # Max upload size
    client_max_body_size 10M;
    
    # Static files
    location /static/ {
        alias /home/healthhub/health_hub/staticfiles/;
        expires 30d;
        add_header Cache-Control "public, immutable";
    }
    
    # Media files
    location /media/ {
        alias /home/healthhub/health_hub/media/;
        expires 7d;
    }
    
    # Proxy to Gunicorn
    location / {
        proxy_pass http://healthhub;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_redirect off;
    }
}
```

### 3. Enable Site

```bash
sudo ln -s /etc/nginx/sites-available/healthhub /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

---

## Security Configuration

### 1. SSL Certificate (Let's Encrypt)

```bash
sudo apt-get install certbot python3-certbot-nginx
sudo certbot --nginx -d yourdomain.com -d www.yourdomain.com
```

### 2. Firewall Configuration

```bash
sudo ufw allow 'Nginx Full'
sudo ufw allow OpenSSH
sudo ufw enable
```

### 3. File Permissions

```bash
# Set proper permissions
chmod 755 /home/healthhub/health_hub
chmod 644 /home/healthhub/health_hub/.env
chmod -R 755 /home/healthhub/health_hub/staticfiles
chmod -R 755 /home/healthhub/health_hub/media
```

---

## Deployment Options

### Option 1: Systemd Service (Recommended)

Create `/etc/systemd/system/healthhub.service`:

```ini
[Unit]
Description=Health Hub Gunicorn Service
After=network.target

[Service]
Type=notify
User=healthhub
Group=healthhub
WorkingDirectory=/home/healthhub/health_hub
Environment="PATH=/home/healthhub/health_hub/.venv/bin"
ExecStart=/home/healthhub/health_hub/.venv/bin/gunicorn \
    --workers 4 \
    --bind 127.0.0.1:8000 \
    --timeout 120 \
    --access-logfile /home/healthhub/health_hub/logs/gunicorn_access.log \
    --error-logfile /home/healthhub/health_hub/logs/gunicorn_error.log \
    --log-level info \
    health_hub.wsgi:application

[Install]
WantedBy=multi-user.target
```

**Start service:**

```bash
sudo systemctl daemon-reload
sudo systemctl start healthhub
sudo systemctl enable healthhub
sudo systemctl status healthhub
```

### Option 2: Docker Deployment

```bash
# Build image
docker build -t healthhub:latest .

# Run with docker-compose
docker-compose -f docker-compose.prod.yml up -d

# Check logs
docker-compose logs -f web
```

### Option 3: Supervisor

Create `/etc/supervisor/conf.d/healthhub.conf`:

```ini
[program:healthhub]
command=/home/healthhub/health_hub/.venv/bin/gunicorn --workers 4 --bind 127.0.0.1:8000 health_hub.wsgi:application
directory=/home/healthhub/health_hub
user=healthhub
autostart=true
autorestart=true
redirect_stderr=true
stdout_logfile=/home/healthhub/health_hub/logs/gunicorn.log
```

```bash
sudo supervisorctl reread
sudo supervisorctl update
sudo supervisorctl start healthhub
```

---

## Post-Deployment

### 1. Verify Deployment

```bash
# Check service status
sudo systemctl status healthhub

# Check Nginx status
sudo systemctl status nginx

# Test application
curl -I https://yourdomain.com

# Check logs
tail -f /home/healthhub/health_hub/logs/django.log
tail -f /var/log/nginx/healthhub_error.log
```

### 2. Create Admin User

```bash
python manage.py createsuperuser
```

### 3. Test All Features

- [ ] Login/Register
- [ ] Medicine Store
- [ ] Symptom Checker
- [ ] Report Analyzer
- [ ] Checkout & Payment
- [ ] Admin Panel

### 4. Configure Cron Jobs

```bash
crontab -e
```

```cron
# Backup database daily at 2 AM
0 2 * * * /home/healthhub/health_hub/scripts/backup_db.sh

# Clean old media files weekly
0 3 * * 0 /home/healthhub/health_hub/scripts/cleanup_media.sh

# Renew SSL certificate
0 0 1 * * certbot renew --quiet
```

---

## Monitoring

### 1. Application Monitoring

**Install Sentry (Optional):**

```bash
pip install sentry-sdk
```

Add to `settings.py`:

```python
import sentry_sdk
from sentry_sdk.integrations.django import DjangoIntegration

if not DEBUG:
    sentry_sdk.init(
        dsn=config('SENTRY_DSN'),
        integrations=[DjangoIntegration()],
        traces_sample_rate=0.1,
    )
```

### 2. Server Monitoring

```bash
# Install monitoring tools
sudo apt-get install htop iotop nethogs

# Monitor processes
htop

# Monitor disk usage
df -h

# Monitor logs
tail -f /home/healthhub/health_hub/logs/django.log
```

### 3. Database Monitoring

```bash
# Check database size
sudo -u postgres psql -c "SELECT pg_size_pretty(pg_database_size('healthhub_db'));"

# Check active connections
sudo -u postgres psql -c "SELECT count(*) FROM pg_stat_activity WHERE datname='healthhub_db';"
```

---

## Backup Strategy

### 1. Database Backup Script

Create `/home/healthhub/health_hub/scripts/backup_db.sh`:

```bash
#!/bin/bash
BACKUP_DIR="/home/healthhub/backups/db"
DATE=$(date +%Y%m%d_%H%M%S)
FILENAME="healthhub_db_$DATE.sql.gz"

mkdir -p $BACKUP_DIR

# Backup database
pg_dump -U healthhub_user healthhub_db | gzip > $BACKUP_DIR/$FILENAME

# Keep only last 30 days
find $BACKUP_DIR -name "*.sql.gz" -mtime +30 -delete

echo "Backup completed: $FILENAME"
```

```bash
chmod +x /home/healthhub/health_hub/scripts/backup_db.sh
```

### 2. Media Files Backup

```bash
#!/bin/bash
BACKUP_DIR="/home/healthhub/backups/media"
DATE=$(date +%Y%m%d_%H%M%S)
FILENAME="media_$DATE.tar.gz"

mkdir -p $BACKUP_DIR

# Backup media files
tar -czf $BACKUP_DIR/$FILENAME /home/healthhub/health_hub/media/

# Keep only last 7 days
find $BACKUP_DIR -name "*.tar.gz" -mtime +7 -delete

echo "Media backup completed: $FILENAME"
```

### 3. Restore from Backup

```bash
# Restore database
gunzip < backup.sql.gz | psql -U healthhub_user healthhub_db

# Restore media files
tar -xzf media_backup.tar.gz -C /
```

---

## Scaling

### Horizontal Scaling

1. **Load Balancer**: Use Nginx or HAProxy
2. **Multiple App Servers**: Run multiple Gunicorn instances
3. **Shared Database**: Use PostgreSQL with connection pooling
4. **Shared Media Storage**: Use S3 or similar

### Vertical Scaling

1. **Increase Workers**: Adjust Gunicorn workers (2-4 × CPU cores)
2. **Database Optimization**: Add indexes, optimize queries
3. **Caching**: Implement Redis for session/cache storage

---

## Troubleshooting

### Common Issues

**502 Bad Gateway**
- Check Gunicorn is running: `sudo systemctl status healthhub`
- Check logs: `tail -f /home/healthhub/health_hub/logs/gunicorn_error.log`

**Static Files Not Loading**
- Run `collectstatic` again
- Check Nginx configuration
- Verify file permissions

**Database Connection Error**
- Check PostgreSQL is running: `sudo systemctl status postgresql`
- Verify DATABASE_URL in `.env`
- Check database user permissions

**SSL Certificate Issues**
- Renew certificate: `sudo certbot renew`
- Check certificate expiry: `sudo certbot certificates`

---

## Maintenance

### Regular Tasks

**Daily:**
- Monitor logs for errors
- Check disk space
- Verify backups completed

**Weekly:**
- Review application performance
- Check for security updates
- Clean old log files

**Monthly:**
- Update dependencies
- Review and optimize database
- Test backup restoration
- Security audit

### Updates

```bash
# Pull latest code
git pull origin main

# Install new dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Collect static files
python manage.py collectstatic --noinput

# Restart service
sudo systemctl restart healthhub
```

---

## Support

For deployment issues:
1. Check logs in `/home/healthhub/health_hub/logs/`
2. Review Nginx logs in `/var/log/nginx/`
3. Check system logs: `sudo journalctl -u healthhub`
4. Consult [TESTING.md](TESTING.md) for troubleshooting

---

**Last Updated**: 2025-11-17  
**Version**: 1.0
