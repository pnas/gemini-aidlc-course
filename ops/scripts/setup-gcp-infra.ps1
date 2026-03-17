# Setup GCP Infrastructure
# Run this script once to initialize the project resources.

$PROJECT_ID = "your-project-id"
$REGION = "europe-west1"
$DB_INSTANCE_NAME = "ideation-db-instance"
$DB_NAME = "ideation_portal"
$DB_USER = "ideation_user"
$DB_PASS = "change-me-secure-password" # CHANGE THIS!
$SECRET_KEY = "django-insecure-change-me-production-key" # CHANGE THIS!

# 1. Configuration
gcloud config set project $PROJECT_ID

# 2. Enable APIs
Write-Host "Enabling APIs..."
gcloud services enable run.googleapis.com sqladmin.googleapis.com cloudbuild.googleapis.com secretmanager.googleapis.com artifactregistry.googleapis.com

# 3. Create Cloud SQL Instance
Write-Host "Creating Cloud SQL Instance (this may take 5-10 minutes)..."
gcloud sql instances create $DB_INSTANCE_NAME `
    --database-version=POSTGRES_15 `
    --cpu=1 --memory=4GB `
    --region=$REGION `
    --root-password=$DB_PASS

# 4. Create Database and User
Write-Host "Configuring Database..."
gcloud sql databases create $DB_NAME --instance=$DB_INSTANCE_NAME
gcloud sql users create $DB_USER --instance=$DB_INSTANCE_NAME --password=$DB_PASS

# 5. Create Secrets
Write-Host "Creating Secrets..."
# Django Secret Key
$SECRET_KEY | gcloud secrets create django-settings-secret-key --data-file=- --replication-policy=automatic
# Database URL (Constructed)
# Format: postgres://USER:PASS@//cloudsql/PROJECT:REGION:INSTANCE/DB
$DB_URL = "postgres://$($DB_USER):$($DB_PASS)@//cloudsql/$($PROJECT_ID):$($REGION):$($DB_INSTANCE_NAME)/$($DB_NAME)"
$DB_URL | gcloud secrets create django-settings-db-url --data-file=- --replication-policy=automatic

Write-Host "Infrastructure setup complete!"
