# Personal API

A lightweight REST API built with Python and Flask, deployed on a Linux VPS behind an Nginx reverse proxy. Built as part of the HNG DevOps Track — Stage 1.

---

## Tech Stack

- **Language:** Python 3
- **Framework:** Flask
- **Server:** Nginx (reverse proxy)
- **Process Manager:** systemd
- **Hosting:** AWS EC2 (Ubuntu)

---

## Live Deployment

**Base URL:** `http://18.116.237.252`

---

## Endpoints

### `GET /`
Returns a confirmation that the API is running.

**Response:**
```json
{
  "message": "API is running"
}
```

---

### `GET /health`
Health check endpoint.

**Response:**
```json
{
  "message": "healthy"
}
```

---

### `GET /me`
Returns the developer's profile information.

**Response:**
```json
{
  "name": "Adebayo Adewumi Victor",
  "email": "adewumiv3@gmail.com",
  "github": "https://github.com/Adewumicrown"
}
```

---

## Run Locally

### Prerequisites
- Python 3.8+
- pip

### Steps

```bash
# Clone the repository
git clone https://github.com/Adewumicrown/your-repo-name.git
cd your-repo-name

# Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Start the app
python app.py
```

The API will be available at `http://localhost:5000`.

Test it:

```bash
curl http://localhost:5000/
curl http://localhost:5000/health
curl http://localhost:5000/me
```

---

## Deployment Overview

The app runs on port `5000` internally and is not exposed directly to the internet. Nginx listens on port `80` and proxies all incoming traffic to the Flask app.

```
Client → port 80 → Nginx → port 5000 → Flask app
```

systemd keeps the service running persistently and restarts it automatically if it ever crashes or the server reboots.

---

## Project Structure

```
.
├── app.py              # Main Flask application
├── requirements.txt    # Python dependencies
└── README.md           # Project documentation
```
