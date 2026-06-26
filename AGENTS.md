```markdown
# AGENTS.md

## Stack

- **Python**: Main programming language.
- **Flask**: Lightweight web framework for handling requests and webhooks.
- **Requests**: HTTP client for sending requests to email provider APIs.
- **Provider SDKs**: Official SDKs for SES, SendGrid, and Mailgun.
- **SQLAlchemy**: ORM for database operations, used for configuration storage like API keys and logs.
- **Celery**: Task queue for handling asynchronous email sending and webhook processing.
- **Gunicorn**: WSGI server for running the Flask application in production.
- **pytest**: Testing framework to ensure code quality.
- **docker**: Containerization tool to package application and its dependencies.
- **GitHub Actions**: Continuous Integration for testing and deployment process.

## Project Structure

```
email-provider-integration-service/
├── app/
│   ├── __init__.py         # Initialize Flask app and configurations
│   ├── config.py           # Configuration management (secure transport, API keys)
│   ├── email_clients/      # Contains SES, SendGrid, Mailgun API client handlers
│   ├── models.py           # Database models for storing configurations and logs
│   ├── routes.py           # Flask routes including webhook endpoints
│   ├── tasks.py            # Celery tasks for email operations
│   └── utils.py            # Utility functions (e.g., response normalization, error handling)
├── tests/
│   ├── test_email_clients.py   # Unit tests for email client handlers
│   ├── test_routes.py          # Unit tests for Flask routes
│   ├── test_tasks.py           # Unit tests for Celery tasks
│   └── conftest.py             # pytest fixtures
├── Dockerfile               # Docker instructions to build application image
├── docker-compose.yml       # Define and run multi-container Docker applications
├── requirements.txt         # Python dependencies
└── tasks.md                 # Breakdown of development tasks from specs
```

## Required Workflow

1. **Read Specs**: Interpret specifications to understand the complete service functionality.
2. **Create tasks.md**: Break down specifications into actionable development tasks.
3. **Implement**: Start coding following tasks from tasks.md and scaffolding guidelines.
4. **Test**: Write and run tests using `pytest` ensuring 90% code coverage.
5. **Validate**: Confirm implementation meets all specifications and passes tests.

## Coding Conventions

- Follow PEP 8 for Python code style.
- Functions and variable names should be descriptive and use `snake_case`.
- Class names should use `CamelCase`.
- Use environment variables for sensitive information like API keys, never hard-code.
- Log at appropriate levels (`DEBUG`, `INFO`, `WARNING`, `ERROR`).

## Testing

- Use `pytest` for writing tests.
- Aim for at least 90% unit test coverage on email client operations and webhook handling.
- Mock external API calls using `unittest.mock` or `responses` library.
- Use `tox` to manage and run tests in isolated environments.

## Docker & CI

- **Dockerfile**: Multistage builds to optimize the size of the final container image.
- **docker-compose.yml**: To orchestrate application service, database, and Celery worker.
- **CI/CD**:
  - Use GitHub Actions to automate builds and testing.
  - Workflow should include steps to build Docker image, run tests, and optionally deploy to a staging environment.
  - Configure webhook notifications for CI status.

## Constraints

- All API keys and secrets should be handled securely.
- Ensure idempotency in webhook handling to avoid duplicate processing.
- Never log sensitive information.
- Code must be production-ready, ensuring robustness and scalability.
- Follow best security practices, especially with respect to API key rotation and data transport security.
```