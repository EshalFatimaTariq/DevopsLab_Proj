# AWS EC2 Ubuntu Deployment Guide (232033_DEVOPS)

1. Launch an Ubuntu 22.04/24.04 EC2 instance (`t3.small` or higher recommended).
2. Configure Security Group inbound rules: SSH (22), HTTP (80), HTTPS (443).
3. Install Docker Engine and Docker Compose V2 on the instance.
4. Clone this repository to `/opt/232033_DEVOPS`, copy `.env.example` to `.env`, and set strong secrets.
5. Run `docker compose up -d --build` and configure Nginx as a reverse proxy for ports `3000`, `8080`, and `8000`.
6. Add `EC2_HOST`, `EC2_USER`, and `EC2_SSH_KEY` to GitHub Repository Secrets for automated deployment.
