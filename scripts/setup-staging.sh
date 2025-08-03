#!/bin/bash

# Staging Environment Setup Script
set -e

echo "🏭 Setting up MPC Engine Staging Environment"

# Check if running as root or with sudo
if [ "$EUID" -ne 0 ]; then
    echo "❌ Please run this script as root or with sudo"
    exit 1
fi

# Check required tools
command -v docker >/dev/null 2>&1 || { echo "❌ Docker is required but not installed. Aborting." >&2; exit 1; }
command -v docker-compose >/dev/null 2>&1 || { echo "❌ Docker Compose is required but not installed. Aborting." >&2; exit 1; }

# Check if .env.staging exists
if [ ! -f .env.staging ]; then
    echo "❌ .env.staging file not found. Please create it from .env.staging.example"
    exit 1
fi

# Source environment variables
set -a
source .env.staging
set +a

# Validate required environment variables
REQUIRED_VARS=(
    "POSTGRES_DB"
    "POSTGRES_USER"
    "POSTGRES_PASSWORD"
    "REDIS_PASSWORD"
    "SECRET_KEY"
    "SENTRY_DSN"
)

for var in "${REQUIRED_VARS[@]}"; do
    if [ -z "${!var}" ]; then
        echo "❌ Required environment variable $var is not set"
        exit 1
    fi
done

# Create necessary directories with proper permissions
echo "📁 Creating necessary directories..."
mkdir -p /opt/mpc-engine/{logs,backups,uploads,static/videos,ssl/certs,ssl/private}
chown -R 1000:1000 /opt/mpc-engine

# Set up SSL certificates (if not exists)
echo "🔐 Setting up SSL certificates..."
if [ ! -f /opt/mpc-engine/ssl/certs/staging.crt ]; then
    echo "📝 Generating self-signed SSL certificate for staging..."
    openssl req -x509 -nodes -days 365 -newkey rsa:2048 \
        -keyout /opt/mpc-engine/ssl/private/staging.key \
        -out /opt/mpc-engine/ssl/certs/staging.crt \
        -subj "/C=US/ST=State/L=City/O=Organization/OU=OrgUnit/CN=staging.mpcengine.com"
    chmod 600 /opt/mpc-engine/ssl/private/staging.key
    chmod 644 /opt/mpc-engine/ssl/certs/staging.crt
fi

# Set up Docker secrets
echo "🔒 Setting up Docker secrets..."
echo "$POSTGRES_PASSWORD" | docker secret create postgres_password - 2>/dev/null || echo "Secret already exists"
echo "$REDIS_PASSWORD" | docker secret create redis_password - 2>/dev/null || echo "Secret already exists"
echo "$SECRET_KEY" | docker secret create app_secret_key - 2>/dev/null || echo "Secret already exists"

# Pull latest images
echo "📥 Pulling latest Docker images..."
docker-compose -f docker-compose.staging.yml pull

# Create and start staging services
echo "🚀 Starting staging services..."
docker-compose -f docker-compose.staging.yml up -d postgres-staging redis-staging

# Wait for databases to be ready
echo "⏳ Waiting for databases to be ready..."
sleep 20

# Check database connectivity
echo "🔍 Checking database connectivity..."
docker-compose -f docker-compose.staging.yml exec -T postgres-staging pg_isready -U $POSTGRES_USER -d $POSTGRES_DB

# Run database migrations
echo "🗃️ Running database migrations..."
docker-compose -f docker-compose.staging.yml run --rm backend-staging python -m alembic upgrade head

# Seed staging database with test data
echo "🌱 Seeding staging database..."
docker-compose -f docker-compose.staging.yml run --rm backend-staging python scripts/seed_staging_data.py

# Start all services
echo "🚀 Starting all staging services..."
docker-compose -f docker-compose.staging.yml up -d

# Wait for all services to be ready
echo "⏳ Waiting for all services to be ready..."
sleep 60

# Health checks
echo "🏥 Running health checks..."

services=(
    "http://localhost:8000/health:Backend"
    "http://localhost/health:Frontend"
    "http://localhost:9090:Prometheus"
    "http://localhost:3001:Grafana"
)

for service in "${services[@]}"; do
    url="${service%:*}"
    name="${service#*:}"
    
    if curl -f "$url" >/dev/null 2>&1; then
        echo "✅ $name is healthy"
    else
        echo "⚠️ $name health check failed"
    fi
done

# Run smoke tests
echo "🧪 Running smoke tests..."
docker-compose -f docker-compose.staging.yml exec -T backend-staging pytest tests/smoke/ -v

# Set up monitoring alerts
echo "📊 Setting up monitoring alerts..."
curl -X POST http://localhost:3001/api/alerts \
    -H "Authorization: Bearer $(curl -X POST http://localhost:3001/api/auth/login -d '{"user":"admin","password":"'$GRAFANA_PASSWORD'"}' | jq -r .token)" \
    -H "Content-Type: application/json" \
    -d @monitoring/grafana/alerts/staging-alerts.json 2>/dev/null || echo "⚠️ Could not set up alerts automatically"

# Set up log rotation
echo "📜 Setting up log rotation..."
cat > /etc/logrotate.d/mpc-staging << EOF
/opt/mpc-engine/logs/*.log {
    daily
    rotate 30
    compress
    delaycompress
    missingok
    notifempty
    copytruncate
}
EOF

# Set up backup cron job
echo "💾 Setting up backup cron job..."
(crontab -l 2>/dev/null; echo "0 2 * * * /opt/mpc-engine/scripts/backup-staging.sh") | crontab -

# Create systemd service for auto-start
echo "🔧 Creating systemd service..."
cat > /etc/systemd/system/mpc-staging.service << EOF
[Unit]
Description=MPC Engine Staging
Requires=docker.service
After=docker.service

[Service]
Type=oneshot
RemainAfterExit=yes
WorkingDirectory=/opt/mpc-engine
ExecStart=/usr/local/bin/docker-compose -f docker-compose.staging.yml up -d
ExecStop=/usr/local/bin/docker-compose -f docker-compose.staging.yml down
TimeoutStartSec=0

[Install]
WantedBy=multi-user.target
EOF

systemctl daemon-reload
systemctl enable mpc-staging.service

# Display staging information
echo ""
echo "🎉 Staging environment is ready!"
echo ""
echo "📍 Service URLs:"
echo "   Application:  https://staging.mpcengine.com"
echo "   API:          https://staging-api.mpcengine.com"
echo "   Monitoring:   http://localhost:3001 (admin / $GRAFANA_PASSWORD)"
echo "   Prometheus:   http://localhost:9090"
echo "   Load Testing: http://localhost:8089"
echo ""
echo "🔧 Management Commands:"
echo "   Status:       systemctl status mpc-staging"
echo "   Start:        systemctl start mpc-staging"
echo "   Stop:         systemctl stop mpc-staging"
echo "   Logs:         docker-compose -f docker-compose.staging.yml logs -f"
echo "   Shell:        docker-compose -f docker-compose.staging.yml exec backend-staging bash"
echo ""
echo "📊 Monitoring:"
echo "   - Prometheus metrics: http://localhost:9090"
echo "   - Grafana dashboards: http://localhost:3001"
echo "   - Application logs: /opt/mpc-engine/logs/"
echo "   - System logs: journalctl -u mpc-staging -f"
echo ""
echo "🧪 Testing:"
echo "   - Load testing: http://localhost:8089"
echo "   - API testing: curl https://staging-api.mpcengine.com/api/v1/health"
echo "   - Fourier scenes: curl https://staging-api.mpcengine.com/api/v1/scenes | jq '.[] | select(.id | contains(\"fourier\"))'"
echo ""
echo "🔒 Security:"
echo "   - SSL certificate: /opt/mpc-engine/ssl/certs/staging.crt"
echo "   - Environment vars: /opt/mpc-engine/.env.staging"
echo "   - Secrets: Docker secrets (postgres_password, redis_password, app_secret_key)"
echo ""

echo "✨ Staging environment setup complete!"
echo "🚨 Don't forget to update DNS records to point to this server!"