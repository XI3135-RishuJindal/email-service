# Email Provider Integration Service

This service provides integration with major email providers like SES, SendGrid, and Mailgun, allowing for sending templated verification emails.

## Features

- Send verification emails through provider APIs.
- Normalize responses and errors from different providers.
- Rotate API keys securely.
- Handle webhook events for delivery and bounces.

## Getting Started

### Prerequisites

- Docker
- Docker Compose (if required)

### Setup

1. Clone the repository.
2. Copy `.env.example` to `.env` and fill in the necessary credentials.
3. Build the Docker image:
   ```bash
   docker build -t email-provider-service .
   ```  
4. Run the service:
   ```bash
   docker run -p 8000:8000 --env-file .env email-provider-service
   ```

## Usage

- Access the health check endpoint to verify the service is running:
  ```
  http://localhost:8000/health
  ```

## Testing

Run the included test suite:
  ```bash
  pytest tests/
  ```