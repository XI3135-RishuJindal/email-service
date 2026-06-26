# Email Provider Integration Service

This Email Provider Integration Service is designed to send templated verification emails using various provider APIs like SES, SendGrid, and Mailgun. It normalizes provider-specific responses, handles errors, supports API key rotation, and securely transports data. Additionally, it optionally ingests delivery and bounce webhooks from the providers.

## Features
- Send verification emails via SES/SendGrid/Mailgun API
- Normalize responses and handle errors from the provider
- Health check endpoint to monitor service status
- API key rotation supported
- Docker support for containerization
- Environment variables managed via `.env` file

## Technology Stack
- **Languages:** Python
- **APIs:** SES, SendGrid, Mailgun
- **Architecture:** Hexagonal Architecture
- **Containerization:** Docker

## Getting Started

### Prerequisites
- Docker
- Python 3.9+

### Installation
1. Clone the repository.
2. Copy `.env.example` to `.env` and fill out the required variables.
3. Build the Docker image with `docker build -t email-integration-service .`

### Running the Service
1. Run the Docker container using: `docker run -p 80:80 email-integration-service`
2. Access the health check endpoint at `http://localhost:80/health`.

### Running Tests
- To run tests, execute: `pytest tests/`