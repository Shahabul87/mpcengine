# MPC Engine Deployment Guide

## Overview

This guide provides step-by-step instructions for deploying MPC Engine across different environments with enterprise-level separation.

## Prerequisites

### System Requirements

#### Development Environment
- Docker Desktop 20.10+
- Docker Compose 2.0+
- 8GB RAM minimum
- 20GB free disk space

#### Staging Environment
- Ubuntu 22.04 LTS or CentOS 8+
- Docker 20.10+
- Docker Compose 2.0+
- 16GB RAM minimum
- 100GB free disk space
- Static IP address
- Domain name for staging

#### Production Environment
- Ubuntu 22.04 LTS (recommended)
- Docker 20.10+ with Swarm mode
- 32GB RAM minimum
- 500GB free disk space (SSD recommended)
- Load balancer (nginx/HAProxy)
- SSL certificates
- Domain name with CDN
- AWS account for backups
- Monitoring tools

### Required Access
- GitHub repository access
- Container registry access (GitHub Container Registry)
- Cloud provider access (AWS/GCP/Azure)
- Domain DNS management
- SSL certificate authority

## Environment Deployments

### 1. Development Environment

The development environment is designed for local development and testing.

#### Quick Start

```bash
# Clone the repository
git clone https://github.com/your-org/mpc-engine.git
cd mpc-engine

# Run the development setup script
chmod +x scripts/setup-development.sh
./scripts/setup-development.sh
```

#### Manual Setup

```bash
# Create development environment file
cp .env.development.example .env.development

# Start development services
docker-compose -f docker-compose.development.yml up -d

# Run database migrations
docker-compose -f docker-compose.development.yml exec backend-dev python -m alembic upgrade head

# Access the application
# Frontend: http://localhost:3000
# Backend API: http://localhost:8000
# API Docs: http://localhost:8000/docs
```

#### Development URLs
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **PgAdmin**: http://localhost:5050
- **Flower (Celery)**: http://localhost:5555
- **MailHog**: http://localhost:8025
- **Fourier Studio**: http://localhost:3000/fourier

### 2. Staging Environment

The staging environment mirrors production for testing and validation.

#### Prerequisites
- Ubuntu 22.04 LTS server
- Staging domain (e.g., staging.mpcengine.com)
- SSL certificate for staging domain

#### Deployment Steps

```bash
# Connect to staging server
ssh user@staging-server

# Clone repository
git clone https://github.com/your-org/mpc-engine.git
cd mpc-engine

# Create staging environment file
cp .env.staging.example .env.staging
# Edit .env.staging with real staging values
nano .env.staging

# Run staging setup script
sudo chmod +x scripts/setup-staging.sh
sudo ./scripts/setup-staging.sh
```

#### Staging Configuration

Key staging environment variables:
```bash
POSTGRES_DB=mpc_engine_staging
POSTGRES_PASSWORD=<strong-password>
REDIS_PASSWORD=<redis-password>
SECRET_KEY=<32-character-secret>
SENTRY_DSN=<staging-sentry-dsn>
STAGING_API_URL=https://staging-api.mpcengine.com
STAGING_FRONTEND_URL=https://staging.mpcengine.com
```

#### Post-Deployment Verification

```bash
# Check service health
curl https://staging.mpcengine.com/health
curl https://staging-api.mpcengine.com/api/v1/health

# Run staging tests
docker-compose -f docker-compose.staging.yml exec backend-staging pytest tests/integration/

# Check Fourier scenes
curl https://staging-api.mpcengine.com/api/v1/scenes | jq '.[] | select(.id | contains("fourier"))'
```

### 3. Production Environment

The production environment is the live system serving end users.

#### Prerequisites
- Production server with Ubuntu 22.04 LTS
- Production domains (mpcengine.com, api.mpcengine.com)
- Valid SSL certificates
- AWS account for backups
- Email service (SendGrid/AWS SES)
- Monitoring service (New Relic/DataDog)

#### Deployment Steps

```bash
# Connect to production server
ssh user@production-server

# Clone repository
git clone https://github.com/your-org/mpc-engine.git
cd mpc-engine

# Create production environment file
cp .env.production.example .env.production
# IMPORTANT: Fill in all production values
nano .env.production

# Run production setup script (requires confirmation)
sudo chmod +x scripts/setup-production.sh
sudo ./scripts/setup-production.sh
```

#### Production Configuration

Critical production environment variables:
```bash
# Database
POSTGRES_DB=mpc_engine_production
POSTGRES_PASSWORD=<very-strong-password-32-chars>
POSTGRES_REPLICATION_PASSWORD=<replication-password>

# Security
SECRET_KEY=<32-character-secret>
JWT_SECRET=<32-character-jwt-secret>
ENCRYPTION_KEY=<32-character-encryption-key>

# Services
PRODUCTION_API_URL=https://api.mpcengine.com
PRODUCTION_FRONTEND_URL=https://mpcengine.com
SENTRY_DSN=<production-sentry-dsn>
NEW_RELIC_LICENSE_KEY=<newrelic-license>

# AWS
AWS_ACCESS_KEY_ID=<aws-access-key>
AWS_SECRET_ACCESS_KEY=<aws-secret-key>
BACKUP_S3_BUCKET=mpc-engine-backups-prod

# Email
SMTP_HOST=smtp.sendgrid.net
SMTP_PASSWORD=<sendgrid-api-key>
```

## CI/CD Pipeline

### GitHub Actions Workflows

#### Continuous Integration (ci.yml)
Triggers on all pushes and pull requests:
- Runs tests for backend and frontend
- Performs security scanning
- Builds Docker images
- Runs integration tests

#### Staging Deployment (cd-staging.yml)
Triggers on pushes to `develop` branch:
- Deploys to staging environment
- Runs smoke tests
- Performs load testing
- Updates deployment status

#### Production Deployment (cd-production.yml)
Triggers on version tags (v*):
- Performs pre-deployment checks
- Creates database backup
- Blue-green deployment
- Health monitoring
- Automatic rollback on failure

### Manual Deployment Commands

#### Deploy to Staging
```bash
# Push to develop branch
git push origin develop

# Or trigger manually
gh workflow run cd-staging.yml
```

#### Deploy to Production
```bash
# Create and push version tag
git tag v1.0.0
git push origin v1.0.0

# Or trigger manually
gh workflow run cd-production.yml -f version=v1.0.0
```

## Environment Management

### Starting/Stopping Services

#### Development
```bash
# Start
docker-compose -f docker-compose.development.yml up -d

# Stop
docker-compose -f docker-compose.development.yml down

# Restart specific service
docker-compose -f docker-compose.development.yml restart backend-dev
```

#### Staging/Production
```bash
# Start
sudo systemctl start mpc-staging
sudo systemctl start mpc-production

# Stop
sudo systemctl stop mpc-staging
sudo systemctl stop mpc-production

# Status
sudo systemctl status mpc-staging
```

### Monitoring and Logs

#### Development
```bash
# View logs
docker-compose -f docker-compose.development.yml logs -f

# View specific service logs
docker-compose -f docker-compose.development.yml logs -f backend-dev
```

#### Staging/Production
```bash
# System logs
journalctl -u mpc-staging -f
journalctl -u mpc-production -f

# Application logs
docker-compose -f docker-compose.staging.yml logs -f
tail -f /opt/mpc-engine/logs/production.log

# Access monitoring
# Grafana: http://your-server:3001
# Prometheus: http://your-server:9090
```

### Database Operations

#### Migrations
```bash
# Development
docker-compose -f docker-compose.development.yml exec backend-dev python -m alembic upgrade head

# Staging/Production
docker-compose -f docker-compose.staging.yml exec backend-staging python -m alembic upgrade head
```

#### Backups
```bash
# Manual backup
./scripts/backup-production.sh

# View backup status
aws s3 ls s3://mpc-engine-backups-prod/database/

# Restore from backup
./scripts/restore-production.sh backup-filename.sql.gz
```

## Security Considerations

### Development Environment
- Use only development secrets
- No real user data
- Local network only
- Basic authentication

### Staging Environment
- Production-like security measures
- Sanitized or test data only
- VPN access required
- SSL certificates
- Security scanning enabled

### Production Environment
- Enterprise-grade security
- Multi-factor authentication
- Encrypted data at rest and in transit
- Regular security audits
- Compliance monitoring
- Incident response procedures

## Troubleshooting

### Common Issues

#### Services Won't Start
```bash
# Check Docker daemon
sudo systemctl status docker

# Check disk space
df -h

# Check logs for errors
docker-compose logs
```

#### Database Connection Issues
```bash
# Check database status
docker-compose exec postgres-dev pg_isready

# Check connection settings
docker-compose exec backend-dev env | grep DATABASE_URL
```

#### High Memory Usage
```bash
# Check container resources
docker stats

# Scale down if needed
docker-compose up -d --scale celery-worker=1
```

### Health Checks

#### Development
```bash
curl http://localhost:8000/health
curl http://localhost:3000
```

#### Staging/Production
```bash
curl https://staging.mpcengine.com/health
curl https://mpcengine.com/health
curl https://api.mpcengine.com/api/v1/health
```

### Performance Issues

#### Frontend Performance
```bash
# Check bundle size
npm run analyze

# Check lighthouse scores
npx lighthouse http://localhost:3000
```

#### Backend Performance
```bash
# Check API response times
curl -w "@curl-format.txt" http://localhost:8000/api/v1/scenes

# Check database performance
docker-compose exec postgres-primary psql -c "SELECT * FROM pg_stat_activity;"
```

## Rollback Procedures

### Development
```bash
# Reset to clean state
docker-compose -f docker-compose.development.yml down -v
./scripts/setup-development.sh
```

### Staging
```bash
# Rollback to previous image
docker-compose -f docker-compose.staging.yml pull
docker-compose -f docker-compose.staging.yml up -d
```

### Production
```bash
# Automatic rollback is built into CI/CD
# Manual rollback:
./scripts/rollback-production.sh previous-version-tag
```

## Maintenance

### Regular Tasks

#### Daily
- Check service health
- Monitor error rates
- Review backup status

#### Weekly
- Update dependencies
- Review security logs
- Performance analysis

#### Monthly
- Security audit
- Capacity planning
- Disaster recovery test

### Scaling

#### Horizontal Scaling
```bash
# Scale backend services
docker-compose up -d --scale backend-blue=3

# Scale worker services  
docker-compose up -d --scale celery-worker=5
```

#### Vertical Scaling
- Increase server resources
- Update Docker resource limits
- Optimize database configuration

## Support and Maintenance

### Monitoring Alerts
- Application errors
- High response times
- Database issues
- Security incidents
- Resource exhaustion

### Contact Information
- On-call engineer: [on-call rotation]
- DevOps team: devops@mpcengine.com
- Security team: security@mpcengine.com

### Documentation Updates
This guide should be updated whenever:
- New deployment procedures are added
- Environment configurations change
- Security requirements are updated
- Performance optimizations are implemented