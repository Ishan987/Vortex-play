# Deploying VortexPlay on Render (Free Cloud Hosting)

Render provides a free tier suitable for running both Python apps (Django backend and Flask frontend). Follow these steps to host VortexPlay in the cloud.

---

## 1. Create a `render.yaml` Blueprint

Create a `render.yaml` configuration in the root directory to deploy both services together.

```yaml
services:
  # 1. Django Backend API
  - type: web
    name: vortexplay-backend
    env: python
    buildCommand: |
      cd backend
      pip install -r ../requirements.txt
      python manage.py migrate
    startCommand: |
      cd backend
      gunicorn config.wsgi:application --bind 0.0.0.0:$PORT
    envVars:
      - key: PYTHON_VERSION
        value: 3.10.0
      - key: DEBUG
        value: "False"
      - key: SECRET_KEY
        generateValue: true

  # 2. Flask Frontend
  - type: web
    name: vortexplay-frontend
    env: python
    buildCommand: |
      cd frontend
      pip install -r ../requirements.txt
    startCommand: |
      cd frontend
      gunicorn app:app --bind 0.0.0.0:$PORT
    envVars:
      - key: PYTHON_VERSION
        value: 3.10.0
      - key: DJANGO_URL
        fromService:
          name: vortexplay-backend
          type: web
          property: host
```

---

## 2. Deploy Steps

1. **Commit to GitHub**:
   Initialize a Git repository and push your project to GitHub.
   ```bash
   git init
   git add .
   git commit -m "Initial commit of VortexPlay cloud gaming platform"
   ```

2. **Sign up on Render**:
   Go to [Render.com](https://render.com) and sign up using your GitHub account.

3. **Deploy the Blueprint**:
   - In the Render Dashboard, click **New** -> **Blueprint**.
   - Connect your GitHub repository.
   - Render will parse `render.yaml` and create both services (`vortexplay-backend` and `vortexplay-frontend`).
   - Your frontend will be live on `https://vortexplay-frontend.onrender.com`!
