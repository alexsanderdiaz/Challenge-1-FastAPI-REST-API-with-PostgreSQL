Guest Feedback API.

This is a RESTful API built with FastAPI, SQLModel, and PostgreSQL, designed to manage and analyze guest feedback. The entire environment is containerized using Docker for easy deployment.

🚀 Quick Start with Docker
1. Prerequisites
Docker and Docker Compose installed on your machine.

2. Project Setup
Clone the repository and navigate to the project root:

Bash
git clone <your-repo-url>
cd guest-feedback-api
3. Environment Configuration
The application is pre-configured to connect to a PostgreSQL instance. You can customize the connection string in app/database.py or by setting an environment variable in the compose.yaml file.

4. Build and Run
Run the following command to build the image and start the services:

Bash
docker-compose up --build
This command will:

Build the Python environment based on Dockerfile.

Install all dependencies from requirements.txt (FastAPI, SQLModel, etc.).

Start the API on http://localhost:8000.

Automatically create the database tables on startup.

🛠️ API Features
Create Feedback: Send guest reviews with names, ratings (1-5), and comments.

Pagination: Retrieve feedback list in chunks using limit and offset parameters.

Statistics: Access a summary of total feedback count and average rating.

Automatic Docs: Explore and test the API directly at /docs (Swagger UI).
