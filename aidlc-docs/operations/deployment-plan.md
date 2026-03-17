# Deployment Plan - Ideation Portal

## Overview
This plan outlines the steps to deploy the Ideation Portal to Google Cloud Platform (GCP) using Cloud Run and Cloud SQL.

## Architecture
- **Compute**: Google Cloud Run (Serverless Container)
- **Database**: Cloud SQL for PostgreSQL
- **Static Files**: WhiteNoise (Simplified for prototype) / Cloud Storage (Production)
- **Secrets**: Google Secret Manager

## Prerequisites
1.  Google Cloud Project created.
2.  Billing enabled.
3.  `gcloud` CLI installed and authenticated.

## Deployment Steps

### 1. Infrastructure Setup
**Script**: `ops/scripts/setup-gcp-infra.ps1`
- Enable required APIs:
    - `run.googleapis.com`
    - `sqladmin.googleapis.com`
    - `cloudbuild.googleapis.com`
    - `secretmanager.googleapis.com`
- Create Cloud SQL Instance (PostgreSQL 15).
- Create Database (`ideation_portal`) and User.
- Store sensitive configuration in Secret Manager:
    - `DJANGO_SECRET_KEY`
    - `DATABASE_URL`

### 2. Application Deployment
**Script**: `ops/scripts/deploy-app.ps1`
- **Build**: Submit the local Docker context to Cloud Build.
    - Tag: `gcr.io/$PROJECT_ID/ideation-portal`
- **Deploy**: Create/Update the Cloud Run service.
    - Region: `europe-west1` (or user preference)
    - Allow unauthenticated invocations (for demo accessibility).
    - Map secrets as environment variables.

### 3. Post-Deployment
- **Database Migrations**:
    - The `deploy-app.ps1` script includes a step to run migrations.
    - Uses `gcloud run jobs` to execute `python manage.py migrate` securely against the production DB.
- **Create Admin User**:
    - Manual step required to create the first superuser via Cloud Run Job or remote shell.

## Rollback Plan
In case of failure:
1.  **Cloud Run**: Revert to the previous revision using the Cloud Console or `gcloud run services update-traffic`.
2.  **Database**: Restore from the automatic backup taken before major changes (ensure backups are enabled).
