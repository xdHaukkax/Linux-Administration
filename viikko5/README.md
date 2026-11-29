# Week 5 – CI/CD Pipeline and AI Chat Application

## Overview

This project implements a local AI chat application and an automated CI/CD pipeline on a Linux server.

The application uses Flask, Gunicorn and Ollama with the Qwen2.5:3b language model.

## Application

- Framework: Flask
- Application server: Gunicorn
- AI runtime: Ollama
- AI model: Qwen2.5:3b
- Service: systemd
- Reverse proxy: Nginx

The application is available at:

http://128.214.252.10/viikko5/

## CI/CD Pipeline

GitHub Actions automates testing and deployment.

The pipeline contains two jobs:

1. **Test**
   - Installs Python dependencies.
   - Runs Ruff to check code quality.
   - Runs pytest to execute automated tests.

2. **Deploy**
   - Runs only after successful tests.
   - Runs automatically when changes are pushed to the main branch.
   - Connects to the server using SSH.
   - Transfers application files to the server.
   - Installs dependencies and restarts the systemd service.

## Deployment Security

A separate deploy user is used for automated deployment.

SSH keys are stored as GitHub repository secrets. The deploy user has restricted sudo permissions and can only execute the dedicated deployment script.

## Testing

The following tests were performed:

- Ruff code quality checks passed.
- All five application tests passed.
- An intentional failing test was added to verify that the CI pipeline stops when tests fail.
- The failing test was removed, and the pipeline successfully deployed the application again.
- The health endpoint returned status `ok`.
- The application was tested after a server reboot and started automatically.

## Health Check

The application health endpoint is:

`/viikko5/health`

The endpoint returns the application status and deployed Git commit SHA.

Example response:

```json
{
  "commit": "b8f70c06bb055bdee1094c891f27e6807e561d88",
  "status": "ok"
}
```
