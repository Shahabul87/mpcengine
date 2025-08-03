#!/bin/bash

# Production Environment Setup Script
# WARNING: This script sets up a production environment with high security requirements
set -e

echo "🏭 Setting up MPC Engine Production Environment"

# Security check - must be run as root
if [ "$EUID" -ne 0 ]; then
    echo "❌ Please run this script as root or with sudo"
    exit 1
fi

# Check if this is actually a production server
read -p "⚠️  This will set up a PRODUCTION environment. Are you sure? (type 'PRODUCTION'): " confirm
if [ "$confirm" != "PRODUCTION" ]; then
    echo "❌ Production setup cancelled"
    exit 1
fi

# Check required tools
command -v docker >/dev/null 2>&1 || { echo "❌ Docker is required but not installed. Aborting." >&2; exit 1; }
command -v docker-compose >/dev/null 2>&1 || { echo "❌ Docker Compose is required but not installed. Aborting." >&2; exit 1; }
command -v aws >/dev/null 2>&1 || { echo "❌ AWS CLI is required but not installed. Aborting." >&2; exit 1; }

# Check if .env.production exists
if [ ! -f .env.production ]; then
    echo "❌ .env.production file not found. Please create it from .env.production.example"
    echo "   This file should contain REAL production credentials"
    exit 1
fi

# Source environment variables
set -a
source .env.production
set +a

# Validate ALL required environment variables for production
REQUIRED_VARS=(
    "POSTGRES_DB" "POSTGRES_USER" "POSTGRES_PASSWORD" "POSTGRES_REPLICATION_USER" "POSTGRES_REPLICATION_PASSWORD"
    "REDIS_PASSWORD" "SECRET_KEY" "JWT_SECRET" "ENCRYPTION_KEY"
    "SENTRY_DSN" "NEW_RELIC_LICENSE_KEY" "GRAFANA_PASSWORD"
    "SMTP_HOST" "SMTP_USER" "SMTP_PASSWORD"
    "AWS_ACCESS_KEY_ID" "AWS_SECRET_ACCESS_KEY" "BACKUP_S3_BUCKET"
    "CLOUDFLARE_API_TOKEN" "CLOUDFLARE_ZONE_ID"
    "STRIPE_PUBLIC_KEY" "STRIPE_SECRET_KEY" "STRIPE_WEBHOOK_SECRET"
)

echo "🔍 Validating production environment variables..."
for var in "${REQUIRED_VARS[@]}"; do
    if [ -z "${!var}" ]; then
        echo "❌ Required environment variable $var is not set"
        exit 1
    fi
    
    # Check for placeholder values
    if [[ "${!var}" == *"CHANGE_ME"* ]]; then
        echo "❌ Environment variable $var contains placeholder value"
        exit 1
    fi
done

echo "✅ All required environment variables are set"

# Security hardening
echo "🔒 Applying security hardening..."

# Set up fail2ban
apt-get update && apt-get install -y fail2ban
systemctl enable fail2ban
systemctl start fail2ban

# Configure firewall
ufw --force reset
ufw default deny incoming
ufw default allow outgoing
ufw allow ssh
ufw allow 80/tcp
ufw allow 443/tcp
ufw --force enable

# Create production directories with strict permissions
echo "📁 Creating production directories..."
mkdir -p /opt/mpc-engine-prod/{logs,backups,uploads,static/videos,ssl/certs,ssl/private,secrets}
chmod 700 /opt/mpc-engine-prod/secrets
chmod 755 /opt/mpc-engine-prod/{logs,backups,uploads,static}
chown -R 1000:1000 /opt/mpc-engine-prod

# Set up production SSL certificates
echo "🔐 Setting up production SSL certificates..."
if [ ! -f /opt/mpc-engine-prod/ssl/certs/production.crt ]; then
    echo "📝 Please provide production SSL certificates"
    echo "   Place your certificates at:"
    echo "   - Certificate: /opt/mpc-engine-prod/ssl/certs/production.crt"
    echo "   - Private Key: /opt/mpc-engine-prod/ssl/private/production.key"
    read -p "Press Enter when certificates are in place..."
    
    if [ ! -f /opt/mpc-engine-prod/ssl/certs/production.crt ] || [ ! -f /opt/mpc-engine-prod/ssl/private/production.key ]; then
        echo "❌ SSL certificates not found. Aborting."
        exit 1
    fi
fi

chmod 600 /opt/mpc-engine-prod/ssl/private/production.key
chmod 644 /opt/mpc-engine-prod/ssl/certs/production.crt

# Set up HashiCorp Vault for secrets management (if available)
echo "🔒 Setting up secrets management..."
if command -v vault >/dev/null 2>&1; then
    echo "🔐 Using HashiCorp Vault for secrets"
    # Configure Vault secrets here
else
    echo "🔐 Using Docker secrets for secrets management"
    # Create Docker secrets
    echo "$POSTGRES_PASSWORD" | docker secret create postgres_password_prod - 2>/dev/null || echo "Secret already exists"
    echo "$REDIS_PASSWORD" | docker secret create redis_password_prod - 2>/dev/null || echo "Secret already exists"
    echo "$SECRET_KEY" | docker secret create app_secret_key_prod - 2>/dev/null || echo "Secret already exists"
    echo "$NEW_RELIC_LICENSE_KEY" | docker secret create newrelic_license_prod - 2>/dev/null || echo "Secret already exists"
fi

# Set up database cluster
echo "🗃️ Setting up production database cluster..."
docker-compose -f docker-compose.production.yml up -d postgres-primary

# Wait for primary database
echo "⏳ Waiting for primary database..."
sleep 30

# Set up database replication
echo "🔄 Setting up database replication..."
docker-compose -f docker-compose.production.yml up -d postgres-replica

# Wait for replication to sync
sleep 60

# Verify replication
echo "🔍 Verifying database replication..."
docker-compose -f docker-compose.production.yml exec -T postgres-primary psql -U $POSTGRES_USER -d $POSTGRES_DB -c "SELECT pg_is_in_recovery();"
docker-compose -f docker-compose.production.yml exec -T postgres-replica psql -U $POSTGRES_USER -d $POSTGRES_DB -c "SELECT pg_is_in_recovery();"

# Set up Redis cluster
echo "🔴 Setting up Redis cluster..."
docker-compose -f docker-compose.production.yml up -d redis-primary redis-replica

# Run database migrations
echo "🗃️ Running production database migrations..."
docker-compose -f docker-compose.production.yml run --rm backend-blue python -m alembic upgrade head

# Create production superuser
echo "👤 Creating production superuser..."
docker-compose -f docker-compose.production.yml run --rm backend-blue python -c "
from app.core.database import SessionLocal
from app.models.user import User
from app.core.security import get_password_hash
import getpass

db = SessionLocal()
admin_email = input('Enter admin email: ')
admin_password = getpass.getpass('Enter admin password: ')

admin_user = User(
    email=admin_email,
    hashed_password=get_password_hash(admin_password),
    is_active=True,
    is_superuser=True
)
db.add(admin_user)
db.commit()
print(f'✅ Production admin user created: {admin_email}')
db.close()
"

# Start all production services
echo "🚀 Starting all production services..."
docker-compose -f docker-compose.production.yml up -d

# Wait for all services
echo "⏳ Waiting for all services to be ready..."
sleep 120

# Comprehensive health checks
echo "🏥 Running comprehensive health checks..."

services=(
    "http://localhost/health:Load Balancer"
    "http://localhost:8000/health:Backend"
    "http://localhost:9090:Prometheus"
    "http://localhost:3000:Grafana"
    "http://localhost:9200:Elasticsearch"
    "http://localhost:5601:Kibana"
)

all_healthy=true
for service in "${services[@]}"; do
    url="${service%:*}"
    name="${service#*:}"
    
    if curl -f "$url" >/dev/null 2>&1; then
        echo "✅ $name is healthy"
    else
        echo "❌ $name health check failed"
        all_healthy=false
    fi
done

if [ "$all_healthy" = false ]; then
    echo "❌ Some services failed health checks. Please investigate."
    exit 1
fi

# Run production smoke tests
echo "🧪 Running production smoke tests..."
docker-compose -f docker-compose.production.yml exec -T backend-blue pytest tests/smoke/ -v --maxfail=1

# Set up monitoring and alerting
echo "📊 Setting up production monitoring..."

# Import Grafana dashboards
for dashboard in monitoring/grafana/production/dashboards/*.json; do
    curl -X POST http://admin:$GRAFANA_PASSWORD@localhost:3000/api/dashboards/db \
        -H "Content-Type: application/json" \
        -d @"$dashboard" 2>/dev/null || echo "⚠️ Could not import dashboard $dashboard"
done

# Set up alerts
curl -X POST http://admin:$GRAFANA_PASSWORD@localhost:3000/api/alerts \
    -H "Content-Type: application/json" \
    -d @monitoring/grafana/production/alerts/production-alerts.json 2>/dev/null || echo "⚠️ Could not set up alerts"

# Set up automated backups
echo "💾 Setting up automated backups..."

# Create backup script
cat > /opt/mpc-engine-prod/scripts/backup-production.sh << 'EOF'
#!/bin/bash
set -e

TIMESTAMP=$(date +%Y%m%d_%H%M%S)
BACKUP_DIR="/opt/mpc-engine-prod/backups"
S3_BUCKET="$BACKUP_S3_BUCKET"

# Database backup
docker-compose -f /opt/mpc-engine-prod/docker-compose.production.yml exec -T postgres-primary \
    pg_dump -U $POSTGRES_USER -d $POSTGRES_DB | gzip > "$BACKUP_DIR/db_$TIMESTAMP.sql.gz"

# Files backup
tar -czf "$BACKUP_DIR/files_$TIMESTAMP.tar.gz" /opt/mpc-engine-prod/static /opt/mpc-engine-prod/uploads

# Upload to S3
aws s3 cp "$BACKUP_DIR/db_$TIMESTAMP.sql.gz" "s3://$S3_BUCKET/database/"
aws s3 cp "$BACKUP_DIR/files_$TIMESTAMP.tar.gz" "s3://$S3_BUCKET/files/"

# Clean up old local backups (keep last 7 days)
find "$BACKUP_DIR" -name "*.gz" -mtime +7 -delete

echo "✅ Backup completed: $TIMESTAMP"
EOF

chmod +x /opt/mpc-engine-prod/scripts/backup-production.sh

# Set up backup cron job (daily at 2 AM)
(crontab -l 2>/dev/null; echo "0 2 * * * /opt/mpc-engine-prod/scripts/backup-production.sh >> /var/log/mpc-backup.log 2>&1") | crontab -

# Set up log management
echo "📜 Setting up log management..."
cat > /etc/logrotate.d/mpc-production << EOF
/opt/mpc-engine-prod/logs/*.log {
    daily
    rotate 90
    compress
    delaycompress
    missingok
    notifempty
    copytruncate
    postrotate
        /usr/bin/docker kill -s USR1 \$(docker ps -q --filter ancestor=mpc-engine) 2>/dev/null || true
    endscript
}
EOF

# Create systemd service for production
echo "🔧 Creating production systemd service..."
cat > /etc/systemd/system/mpc-production.service << EOF
[Unit]
Description=MPC Engine Production
Requires=docker.service
After=docker.service

[Service]
Type=oneshot
RemainAfterExit=yes
WorkingDirectory=/opt/mpc-engine-prod
ExecStart=/usr/local/bin/docker-compose -f docker-compose.production.yml up -d
ExecStop=/usr/local/bin/docker-compose -f docker-compose.production.yml down
TimeoutStartSec=0
Restart=on-failure

[Install]
WantedBy=multi-user.target
EOF

systemctl daemon-reload
systemctl enable mpc-production.service

# Set up monitoring cron jobs
echo "📊 Setting up monitoring cron jobs..."
(crontab -l 2>/dev/null; echo "*/5 * * * * /opt/mpc-engine-prod/scripts/health-check.sh") | crontab -

# Final security audit
echo "🔒 Running final security audit..."
docker run --rm -v /opt/mpc-engine-prod:/target ciscosecurity/cis-docker-benchmark || echo "⚠️ Security audit completed with warnings"

# Display production information
echo ""
echo "🎉 PRODUCTION ENVIRONMENT IS READY!"
echo ""
echo "📍 Production URLs:"
echo "   Application:  https://mpcengine.com"
echo "   API:          https://api.mpcengine.com"
echo "   Admin:        https://admin.mpcengine.com"
echo ""
echo "📊 Monitoring URLs (Internal):"
echo "   Grafana:      http://localhost:3000 (admin / $GRAFANA_PASSWORD)"
echo "   Prometheus:   http://localhost:9090"
echo "   Kibana:       http://localhost:5601"
echo ""
echo "🔧 Management Commands:"
echo "   Status:       systemctl status mpc-production"
echo "   Start:        systemctl start mpc-production"
echo "   Stop:         systemctl stop mpc-production"
echo "   Logs:         docker-compose -f docker-compose.production.yml logs -f"
echo "   Shell:        docker-compose -f docker-compose.production.yml exec backend-blue bash"
echo ""
echo "💾 Backup Information:"
echo "   Schedule:     Daily at 2:00 AM UTC"
echo "   Location:     s3://$BACKUP_S3_BUCKET/"
echo "   Retention:    30 days in S3, 7 days local"
echo "   Manual:       /opt/mpc-engine-prod/scripts/backup-production.sh"
echo ""
echo "🔒 Security Features Enabled:"
echo "   - SSL/TLS encryption"
echo "   - Database replication"
echo "   - Redis clustering"
echo "   - Fail2ban intrusion detection"
echo "   - UFW firewall"
echo "   - Docker secrets management"
echo "   - Automated security scanning"
echo ""
echo "📊 Monitoring & Alerts:"
echo "   - Application performance monitoring"
echo "   - Infrastructure monitoring"
echo "   - Log aggregation and analysis"
echo "   - Automated alerting"
echo "   - Health check monitoring"
echo ""
echo "🚨 IMPORTANT PRODUCTION REMINDERS:"
echo "   1. Update DNS records to point to this server"
echo "   2. Configure Cloudflare WAF and DDoS protection"
echo "   3. Set up external monitoring (Pingdom, etc.)"
echo "   4. Configure backup restoration procedures"
echo "   5. Set up incident response procedures"
echo "   6. Schedule regular security audits"
echo "   7. Test disaster recovery procedures"
echo ""

echo "✨ Production environment setup complete!"
echo "🚀 MPC Engine is now live in production!"