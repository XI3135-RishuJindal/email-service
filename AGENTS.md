```markdown
# AGENTS.md

## Email Provider Integration Service

### Stack

- **SES/SendGrid/Mailgun API**: For sending templated emails.
- **HTTPS client (e.g., Axios or Fetch)**: To make network requests.
- **Provider SDK**: To handle specific provider integrations.
- **Express (Node.js framework)**: For building the webhook endpoint.
- **dotenv**: For environment variable management.
- **Joi or Yup**: To validate environment configurations and webhook payloads.
- **Node.js with TypeScript**: For writing maintainable and typed server-side code.
- **Jest**: For running unit tests with a target of 90% coverage.

### Project Structure

```
Email-Provider-Integration-Service/
├── src/
│   ├── config/
│   │   └── settings.ts            # Configuration and environment variables.
│   ├── controllers/
│   │   └── webhookController.ts   # Handles incoming webhooks.
│   ├── integrations/
│   │   ├── sesClient.ts           # SES API integration logic.
│   │   ├── sendgridClient.ts      # SendGrid API integration logic.
│   │   └── mailgunClient.ts       # Mailgun API integration logic.
│   ├── middlewares/
│   │   ├── errorHandler.ts        # Central error handling middleware.
│   │   └── apiKeyValidator.ts     # Middleware for API key rotation.
│   ├── models/
│   │   └── emailTemplate.ts       # Email template model and validation.
│   ├── services/
│   │   └── emailService.ts        # Core logic for sending and handling emails.
│   ├── tests/
│   │   └── unit/                  # Contains unit tests for each component.
│   ├── utils/
│   │   └── responseNormalizer.ts  # Normalizes provider responses/errors.
│   ├── app.ts                     # Entry point for the application.
├── .env.example                   # Example environment variables.
├── Dockerfile                     # Docker setup for containerizing the service.
├── docker-compose.yml             # Docker Compose file to manage service dependencies if needed.
├── jest.config.js                 # Configuration file for Jest.
├── package.json                   # Dependencies and scripts.
└── tsconfig.json                  # TypeScript configuration.
```

### Required Workflow

1. **Read Specs**: Thoroughly understand the service responsibilities and capabilities.
2. **Create tasks.md**: Break down the service responsibilities into concrete development tasks.
3. **Implement**: Develop each component according to tasks, following coding conventions and project structure.
4. **Test**: Write comprehensive unit tests using Jest to reach 90% coverage.
5. **Validate**: Ensure adherence to stack requirements and constraints through code review and testing.

### Coding Conventions

- **Naming**: Use camelCase for variables/functions, PascalCase for class names, and SCREAMING_SNAKE_CASE for constants.
- **Style**: Follow Airbnb or Google JavaScript/TypeScript style guide, using ESLint to enforce conventions.
- **Architecture**: Follow a service-oriented approach with clear separation of concerns per folder (`controllers`, `integrations`, `services`). Business logic should reside in `services`.

### Testing

- **Unit Tests**: Write using Jest for each component, focusing on edge cases and error handling.
  - Place tests under `src/tests/unit/`.
  - Achieve at least 90% code coverage and cover main workflow and error scenarios.
- **Run Tests**: `npm test` should run all unit tests and output coverage metrics.

### Docker & CI

- **Dockerfile**:
  - Use a multi-stage build to optimize image size: Start with a Node.js base image, copy source code, install dependencies, build TypeScript, then copy the production build to a final Node.js image.
- **docker-compose.yml**: Define services and any necessary dependencies, such as databases if applicable.
- **CI Pipeline**: Use GitHub Actions or a similar CI tool to automate:
  - Install dependencies and lint code.
  - Build and test the code to ensure 90% coverage.
  - Build Docker image and push to a registry if all checks pass.

### Constraints

- **Do not** expose unencrypted API keys or sensitive data.
- **Ensure** all external calls are made over HTTPS.
- **Always** handle provider-specific error codes and normalize them.
- **Never** commit `.env` files; use `.env.example` for reference.
```
