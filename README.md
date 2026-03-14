# Boutique Vercel Deployment

This is a Flask application for a boutique ordering system, deployed on Vercel with Neon Postgres database.

## Setup Instructions

### 1. Neon Postgres Database
1. Go to [Neon Console](https://console.neon.tech/)
2. Create a new project
3. Copy the connection string (DATABASE_URL)

### 2. Vercel Deployment
1. Install Vercel CLI: `npm install -g vercel`
2. Login: `vercel login`
3. Deploy: `vercel`
4. Set environment variable: `DATABASE_URL` to your Neon connection string
5. Run the database setup: After deployment, you may need to run `python create_db.py` to create the table (or do it manually in Neon)

### 3. Environment Variables
In Vercel dashboard, add:
- `DATABASE_URL`: Your Neon Postgres connection string

## Notes
- File uploads are saved locally and won't persist in Vercel serverless environment. Consider using cloud storage for production.
- The app uses templates and static files served by Vercel.