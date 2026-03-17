# Deploy Application to Cloud Run
# Run this script to build and deploy new code.

$PROJECT_ID = "your-project-id"
$REGION = "europe-west1"
$SERVICE_NAME = "ideation-portal"
$IMAGE_TAG = "gcr.io/$PROJECT_ID/ideation-portal:latest"
$DB_INSTANCE_CONNECTION_NAME = "$PROJECT_ID:$REGION:ideation-db-instance" # Verify this matches setup

# 1. Build and Push Container
Write-Host "Building and Pushing Container..."
gcloud builds submit --tag $IMAGE_TAG .

# 2. Deploy to Cloud Run
Write-Host "Deploying Service..."
gcloud run deploy $SERVICE_NAME `
    --image $IMAGE_TAG `
    --platform managed `
    --region $REGION `
    --allow-unauthenticated `
    --add-cloudsql-instances $DB_INSTANCE_CONNECTION_NAME `
    --set-env-vars "DEBUG=False" `
    --set-env-vars "ALLOWED_HOSTS=*" `
    --set-secrets "SECRET_KEY=django-settings-secret-key:latest" `
    --set-secrets "DATABASE_URL=django-settings-db-url:latest"

# 3. Run Migrations (using Cloud Run Jobs)
Write-Host "Running Database Migrations..."
$JOB_NAME = "migrate-job"

# Create/Update the job
gcloud run jobs create $JOB_NAME `
    --image $IMAGE_TAG `
    --region $REGION `
    --command "python","manage.py","migrate" `
    --add-cloudsql-instances $DB_INSTANCE_CONNECTION_NAME `
    --set-env-vars "DEBUG=False" `
    --set-secrets "SECRET_KEY=django-settings-secret-key:latest" `
    --set-secrets "DATABASE_URL=django-settings-db-url:latest" `
    --execute-now

Write-Host "Deployment complete! Service URL:"
gcloud run services describe $SERVICE_NAME --platform managed --region $REGION --format 'value(status.url)'
