# 🚀 mini-quera - Online Judge System

<div align="center">

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/Python-3.12-blue.svg)](https://www.python.org/downloads/)
[![Django](https://img.shields.io/badge/Django-5.x-0C4B33.svg)](https://www.djangoproject.com/)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED.svg?logo=docker)](https://www.docker.com/)
[![Kubernetes](https://img.shields.io/badge/K8s-Ready-326CE5.svg?logo=kubernetes)](https://kubernetes.io/)

[![Build Status](https://img.shields.io/badge/build-passing-brightgreen.svg)](.)
[![Coverage](https://img.shields.io/badge/coverage-85%25-brightgreen.svg)](.)
[![Code Style](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](.)

[![REST API](https://img.shields.io/badge/API-RESTful-ff69b4.svg)](.)
[![JWT Auth](https://img.shields.io/badge/Auth-JWT-00A8E8.svg)](.)
[![Celery](https://img.shields.io/badge/Celery-Task%20Queue-37814a.svg)](.)

</div>

---

## 📖 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Quick Start](#-quick-start)
- [API Documentation](#-api-documentation)
- [Code Submission Examples](#-code-submission-examples)
- [Architecture](#-architecture)
- [Development](#-development)
- [Deployment](#-deployment)
- [Monitoring](#-monitoring)
- [Contributing](#-contributing)
- [License](#-license)

---

## 🎯 Overview

**mini-quera** is a powerful, production-ready online judge system designed for programming competitions, coding assessments, and educational purposes. Built from the ground up with modern technologies and industry best practices, it provides a complete, scalable platform that can handle everything from small classroom assignments to large-scale international programming contests.

### What Makes mini-quera Special?

Unlike simple code execution platforms, mini-quera offers a comprehensive ecosystem for competitive programming and technical assessment. The system handles the entire lifecycle of a programming problem: from creation and test case management, through secure code execution in isolated containers, to intelligent plagiarism detection that helps maintain academic integrity. Whether you're running a university programming course, organizing a hackathon, or building a coding interview platform, mini-quera provides the infrastructure you need.

The platform's architecture is designed for horizontal scalability, meaning it can grow with your needs. During a contest with hundreds of simultaneous submissions, the system automatically scales judge workers to process submissions in parallel, ensuring participants receive feedback within seconds rather than minutes.

### Primary Use Cases

**Programming Contests and Competitions**
Host competitive programming events with real-time leaderboards, timed contests, and automatic ranking calculations. The contest system supports multiple problems, handles submission queues efficiently, and provides instant feedback to participants. Contest administrators can monitor submissions in real-time and generate detailed reports after the event concludes.

**Educational Assessment and Homework**
Teachers can create assignments with specific deadlines, provide custom test cases, and track student progress over time. The integrated Learning Management System (LMS) allows organizing problems into lessons and classes, making it easy to structure a complete curriculum. Students receive immediate feedback on their submissions, helping them learn from mistakes quickly.

**Technical Interview and Recruitment**
Evaluate candidate coding skills with standardized problems and automated scoring. The system's plagiarism detection ensures candidates complete assessments independently, while detailed execution logs provide insights into their problem-solving approach. Integration with existing HR systems is straightforward through the comprehensive REST API.

**Practice and Skill Development**
Create a practice environment where programmers can improve their skills with a library of problems ranging from beginner to advanced difficulty. The system tracks submission history, execution times, and provides detailed statistics on performance across different problem categories and programming languages.

---

## ✨ Features

### Core Platform Features

**Problem Management System**
The problem management interface allows administrators to create comprehensive programming challenges with rich text descriptions, sample input/output cases, and detailed test data. Each problem supports multiple test cases with individual time and memory limits, enabling fine-grained control over evaluation criteria. Problems can be organized into categories, tagged by difficulty, and linked to specific contests or lessons. The system automatically validates test cases and provides tools for problem setters to verify their solutions before publishing.

**Intelligent Code Submission Engine**
When a user submits code, the system performs a series of sophisticated checks before execution. First, the code is validated for syntax correctness in the target language. Then, it's packaged and sent to an available judge worker running in an isolated Docker container. The execution environment enforces strict resource limits, preventing runaway processes from affecting system stability. Each submission is tracked through its entire lifecycle, from initial receipt through final verdict, with detailed logs available for debugging and analysis.

**Automated Judging Infrastructure**
The judging system operates as a distributed network of worker processes that continuously monitor the submission queue. When a new submission arrives, an available worker claims it, creates a fresh execution container, compiles the code if necessary, and runs it against all test cases. The system captures standard output, standard error, execution time, and memory usage for each test case. Results are aggregated into a final verdict that accurately reflects the submission's correctness and efficiency.

**Contest Management Platform**
The contest system provides comprehensive tools for organizing competitive programming events. Contest creators can set precise start and end times, configure visibility settings, and select problems from the global library. During the contest, a live leaderboard updates in real-time as submissions are judged, showing rankings based on problems solved and penalty time. The system handles tie-breaking automatically and supports various scoring methodologies including ACM-ICPC style ranking.

**Advanced Plagiarism Detection**
mini-quera includes sophisticated code similarity analysis that goes beyond simple text comparison. The plagiarism detection system parses submitted code into abstract syntax trees, normalizes variable names and formatting, and compares structural patterns across submissions. When potential matches are found, the system calculates a similarity score and flags suspicious pairs for manual review. This helps maintain academic integrity in educational settings and ensures fair competition in contests.

**Learning Management Integration**
The built-in LMS functionality allows educators to structure their courses with classes, lessons, and progressive problem sets. Teachers can enroll students, track completion rates, and provide feedback on submissions. Lessons can include instructional content alongside practice problems, creating a cohesive learning experience. The system generates progress reports showing individual and class-wide performance metrics.

### Judging Status Explained

**ACCEPTED (AC)**
This is the goal every programmer strives for. Your solution produced the correct output for every single test case within the specified time and memory limits. The code passed all hidden test cases in addition to the sample cases provided in the problem statement.

**WRONG_ANSWER (WA)**
Your program ran successfully but produced incorrect output for at least one test case. This typically indicates a logic error in your solution, an edge case you haven't considered, or a misunderstanding of the problem requirements. Review your algorithm and test with additional inputs.

**TIME_LIMIT_EXCEEDED (TLE)**
Your solution took longer to execute than the problem's time limit allows. This usually means your algorithm's time complexity is too high for the given constraints. Consider optimizing your approach or using more efficient data structures and algorithms.

**MEMORY_LIMIT_EXCEEDED (MLE)**
Your program consumed more memory than the problem allows. This can happen with inefficient data structures, unbounded recursion, or storing unnecessary data. Analyze your memory usage patterns and look for optimization opportunities.

**RUNTIME_ERROR (RE)**
Your program crashed during execution due to an unhandled exception. Common causes include division by zero, array index out of bounds, null pointer dereference, or stack overflow from deep recursion. Check your error handling and boundary conditions.

**COMPILATION_ERROR (CE)**
Your code failed to compile. The compiler's error output is provided so you can identify and fix syntax errors, missing includes, type mismatches, or other compilation issues. This status doesn't count as a failed submission in most contest formats.

**PENDING**
Your submission is waiting in the queue to be judged. During high-traffic periods like contest starts, there may be a brief delay before judging begins. The system processes submissions in order, and you'll receive your verdict soon.

**RUNNING**
Your code is currently being executed against the test cases. The judge worker is actively testing your solution and will return results once all test cases have been processed.

---

## 🛠 Tech Stack

### Backend Architecture

**Django 5.x with Django REST Framework**
The foundation of mini-quera is built on Django, the mature and secure Python web framework. Django's ORM provides elegant database abstraction, while its authentication system handles user management out of the box. Django REST Framework extends this with powerful tools for building the JSON API, including serializers for data validation, viewsets for CRUD operations, and comprehensive authentication support. The framework's middleware architecture allows clean integration of logging, rate limiting, and request processing.

**PostgreSQL Database**
Production deployments use PostgreSQL, the world's most advanced open-source database. PostgreSQL provides ACID compliance, sophisticated query optimization, and excellent support for concurrent connections. The database stores all application data including user accounts, problem definitions, submission records, contest configurations, and system logs. Connection pooling through PgBouncer ensures efficient database resource utilization under heavy load.

**Redis Caching Layer**
Redis serves multiple critical functions in the mini-quera architecture. It caches frequently accessed data like problem statements and user profiles, dramatically reducing database load. Session storage in Redis enables horizontal scaling of the Django application across multiple instances. The pub/sub functionality powers real-time features like live contest updates. Redis's in-memory nature ensures sub-millisecond response times for cached operations.

**RabbitMQ Message Broker**
RabbitMQ acts as the central nervous system connecting different components of the platform. When a user submits code, a message is published to the submission queue. Celery workers consume these messages, decoupling the web application from the computationally intensive judging process. RabbitMQ's durability guarantees ensure no submissions are lost even during system failures. The broker's management interface provides visibility into queue depths and worker status.

**Celery Distributed Task Queue**
Celery orchestrates all background processing in mini-quera. Beyond code judging, Celery handles periodic tasks like contest state updates, plagiarism analysis, and report generation. The task retry mechanism ensures transient failures don't cause data loss. Celery Beat, the scheduling component, triggers recurring jobs like database cleanup and statistics aggregation. Worker processes can be scaled independently based on demand.

**JWT Authentication**
JSON Web Tokens provide stateless authentication for the API. When users log in, they receive an access token and a refresh token. The access token, valid for a configurable duration, is included in subsequent API requests. When it expires, the refresh token obtains a new access token without requiring re-authentication. This approach scales better than server-side sessions and works seamlessly across distributed deployments.

### Infrastructure Components

**Docker Containerization**
Every component of mini-quera runs in Docker containers, ensuring consistency across development, testing, and production environments. The judge workers take this further by spawning isolated containers for each code submission, providing a secure sandbox that prevents malicious code from accessing the host system. Container resource limits enforce fair usage and prevent any single submission from monopolizing system resources.

**Kubernetes Orchestration**
Production deployments run on Kubernetes, which automates container management across a cluster of machines. Kubernetes handles service discovery, load balancing, health monitoring, and automatic recovery from failures. The Horizontal Pod Autoscaler adjusts the number of running instances based on CPU utilization and custom metrics like queue length. Rolling updates enable zero-downtime deployments when releasing new features.

**Terraform Infrastructure as Code**
The entire cloud infrastructure is defined in Terraform configuration files. This infrastructure-as-code approach enables reproducible deployments, version-controlled infrastructure changes, and easy disaster recovery. The same Terraform configuration can provision identical environments for development, staging, and production, eliminating environment-specific bugs.

**Ansible Configuration Management**
Ansible playbooks handle server configuration, software installation, and ongoing maintenance tasks. The agentless architecture simplifies deployment, requiring only SSH access to target machines. Playbooks are idempotent, meaning they can be run multiple times without unintended side effects. This enables consistent configuration across all servers in the deployment.

**GitHub Actions CI/CD**
Automated pipelines handle testing and deployment. Every pull request triggers linting, unit tests, and security scans. Merges to the development branch automatically deploy to staging environments. Release creation triggers production deployment with health checks and automatic rollback on failure. This automation ensures consistent quality and rapid iteration.

**Prometheus and Grafana Monitoring**
Prometheus collects metrics from all components: application response times, database query performance, queue depths, and system resource utilization. Grafana provides visualization dashboards that give operators real-time visibility into system health. Alert rules notify the operations team of potential issues before they impact users.

### Supported Programming Languages

**Python 3.12**
Python submissions run with a comprehensive standard library and popular packages pre-installed. The interpreter is configured for optimal performance while maintaining compatibility with standard Python code. Memory limits account for Python's interpreter overhead, and time limits accommodate Python's interpreted nature.

**C++ with GCC 11.x**
C++ code is compiled with modern optimizations enabled (`-O2` flag) and C++17 standard support. The compilation process catches syntax errors and type mismatches before execution. Compiled binaries run in isolated containers with strict resource controls. The fast execution speed of compiled C++ code makes it ideal for performance-critical problems.

**Java 17**
Java submissions are compiled with OpenJDK 17 and run on the HotSpot JVM. The warm-up period for JIT compilation is accounted for in time limits. Memory limits include JVM overhead. The Solution class convention simplifies submission requirements while maintaining flexibility for different coding styles.

---

## 🚀 Quick Start

### Prerequisites

Before you begin, ensure your development machine has the following tools installed. Docker provides the most straightforward deployment method, requiring only Docker and Docker Compose. For local development, you'll need Python 3.12, Git for version control, and optionally a code editor like VS Code or PyCharm.

**Required Software:**
- Docker Desktop (for macOS/Windows) or Docker Engine (for Linux)
- Docker Compose (included with Docker Desktop)
- Git for version control
- Python 3.12+ (for local development)
- pip and virtualenv (Python package management)

**Optional Tools:**
- kubectl for Kubernetes management
- Helm for package deployment
- Terraform for infrastructure provisioning
- Your preferred IDE or code editor

### Step 1: Clone the Repository

Start by cloning the mini-quera repository from GitHub to your local machine. This creates a local copy of the entire codebase including all source code, configuration files, and documentation.

```bash
# Clone the repository
git clone https://github.com/dwin-gharibi/mini-quera

# Navigate to the project directory
cd mini-quera

# View the directory structure
ls -la
```

After cloning, you'll see the project's directory structure including the Django application folders, Docker configuration files, infrastructure code, and documentation.

### Step 2: Start with Docker Compose

Docker Compose orchestrates all the services required to run mini-quera. A single command starts the Django web application, Celery workers for background processing, RabbitMQ for message queuing, and the judge workers for code execution.

```bash
# Start all services in detached mode
docker-compose up --build -d

# View running containers
docker-compose ps

# View service logs
docker-compose logs -f
```

The `--build` flag ensures Docker builds fresh images from the Dockerfiles, incorporating any local changes. The `-d` flag runs services in the background, freeing your terminal for other commands.

**Access the Application:**
Once all services are running (this takes about 30-60 seconds on first startup), you can access the application in your web browser at `http://localhost:8000`. The Django admin interface is available at `http://localhost:8000/admin/`.

### Step 3: Create Superuser Account

Before you can use the application, create an administrative user account. This account has full access to the Django admin interface where you can create problems, manage users, and configure the system.

```bash
# Create superuser through Docker
docker-compose exec web python manage.py createsuperuser

# Follow the prompts:
# Username: admin
# Email: admin@example.com
# Password: (your secure password)
# Password (again): (confirm password)
```

The interactive prompt will ask for a username, email address, and password. Choose a strong password as this account has administrative privileges.

### Step 4: Local Development Setup

For active development, running the application directly on your machine (rather than in Docker) provides faster iteration with automatic reloading on code changes.

```bash
# Create a Python virtual environment
python -m venv .venv

# Activate the virtual environment
# On macOS/Linux:
source .venv/bin/activate
# On Windows:
# .venv\Scripts\activate

# Install project dependencies
pip install -r requirements.txt

# Run database migrations
python manage.py migrate

# Start the development server
python manage.py runserver

# In a separate terminal, start Celery worker
celery -A core worker -l info --pool=solo
```

With the development server running, any changes you make to Python files automatically reload, allowing rapid testing and debugging. The Celery worker processes background tasks like code judging.

### Step 5: Verify Installation

Test that everything is working correctly by making an API request.

```bash
# Obtain an authentication token
curl -X POST http://localhost:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "yourpassword"}'

# Use the token to access the API
curl -X GET http://localhost:8000/api/problems/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

If you receive a valid token and can access the problems endpoint, your installation is successful.

---

## 📡 API Documentation

### Base URLs

The API is accessible at different URLs depending on your deployment environment:

- **Development:** `http://localhost:8000/api/`
- **Staging:** `https://staging.mini.quera.org/api/`
- **Production:** `https://api.mini.quera.org/api/`

All API responses are formatted as JSON. Successful requests return appropriate HTTP status codes (200, 201, 204), while errors return 400-series codes with descriptive error messages.

### Authentication Overview

mini-quera uses JWT (JSON Web Token) authentication for all API endpoints. This stateless authentication method scales well across distributed deployments and works seamlessly with mobile and web clients.

**How JWT Authentication Works:**

1. The client sends credentials (username and password) to the token endpoint
2. The server validates credentials and returns two tokens:
   - **Access Token:** Short-lived token (default: 6000 minutes) included in API requests
   - **Refresh Token:** Long-lived token (default: 7 days) used to obtain new access tokens
3. The client includes the access token in the `Authorization` header of subsequent requests
4. When the access token expires, the client uses the refresh token to obtain a new one
5. If the refresh token expires, the user must log in again

**Security Best Practices:**
- Store tokens securely (never in localStorage for web applications)
- Use HTTPS in production to encrypt token transmission
- Implement token rotation for enhanced security
- Set appropriate token lifetimes based on your security requirements

### Token Management Endpoints

#### Obtain Authentication Token

Exchange your username and password for JWT tokens.

```bash
curl -X POST http://localhost:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "admin",
    "password": "yourpassword"
  }'
```

**Successful Response (200 OK):**
```json
{
  "access": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzA1MzQ1NjAwLCJpYXQiOjE3MDUzNDIwMDAsImp0aSI6IjEyMzQ1Njc4OTAiLCJ1c2VyX2lkIjoxfQ.abc123",
  "refresh": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTcwNTk0NjgwMCwiaWF0IjoxNzA1MzQyMDAwLCJqdGkiOiIwOTg3NjU0MzIxIiwidXNlcl9pZCI6MX0.xyz789"
}
```

**Error Response (401 Unauthorized):**
```json
{
  "detail": "No active account found with the given credentials"
}
```

#### Refresh Access Token

When your access token expires, use the refresh token to obtain a new one without re-authenticating.

```bash
curl -X POST http://localhost:8000/api/token/refresh/ \
  -H "Content-Type: application/json" \
  -d '{
    "refresh": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
  }'
```

**Response:**
```json
{
  "access": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.new_access_token..."
}
```

---

## 💻 Code Submission Examples

This section provides comprehensive examples of submitting code solutions through the API. Each example includes the problem description, sample solutions in multiple languages, and the exact curl commands needed to submit.

### Example 1: Submit Python Solution for "A + B"

**Problem Description:**
The classic introductory programming problem asks you to read two integers from standard input and print their sum. This problem tests basic input/output handling and arithmetic operations.

**Input Format:**
Two space-separated integers A and B on a single line, where 1 ≤ A, B ≤ 1000.

**Output Format:**
A single integer representing the sum of A and B.

**Sample Test Cases:**
```
Input: 3 5
Output: 8

Input: 100 200
Output: 300

Input: 1 1
Output: 2
```

**Python Solution:**
```python
# Save this as solution.py
a, b = map(int, input().split())
print(a + b)
```

**Submission Command:**
```bash
# Create the solution file
cat > solution.py << 'EOF'
a, b = map(int, input().split())
print(a + b)
EOF

# Submit to the judge
curl -X POST http://localhost:8000/api/submissions/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: multipart/form-data" \
  -F "problem=1" \
  -F "language=python" \
  -F "code_file=@solution.py"
```

**Expected Response:**
```json
{
  "submission_id": 42,
  "status": "submitted",
  "message": "Your solution has been queued for judging"
}
```

### Example 2: Check Submission Status

After submitting, you'll want to check the judging status. The status endpoint provides detailed information about the execution.

```bash
curl -X GET http://localhost:8000/api/submissions/42/status/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

**Response for Accepted Solution:**
```json
{
  "id": 42,
  "problem": {
    "id": 1,
    "title": "A + B"
  },
  "user": {
    "id": 1,
    "username": "admin"
  },
  "language": "python",
  "status": "ACCEPTED",
  "execution_time": 0.023,
  "memory_used": 9.2,
  "output": "8\n",
  "error": null,
  "test_cases_passed": 5,
  "total_test_cases": 5,
  "created_at": "2024-01-15T10:30:00Z",
  "judged_at": "2024-01-15T10:30:02Z"
}
```

**Response for Wrong Answer:**
```json
{
  "id": 43,
  "status": "WRONG_ANSWER",
  "execution_time": 0.019,
  "output": "7\n",
  "error": null,
  "test_cases_passed": 3,
  "total_test_cases": 5,
  "failed_test_case": {
    "input": "100 200",
    "expected_output": "300",
    "your_output": "7"
  }
}
```

### Example 3: Submit C++ Solution

C++ solutions require compilation before execution. The judge automatically compiles your code with g++ using C++17 standard.

**C++ Solution:**
```cpp
// Save this as solution.cpp
#include <iostream>
using namespace std;

int main() {
    int a, b;
    cin >> a >> b;
    cout << a + b << endl;
    return 0;
}
```

**Submission Command:**
```bash
# Create the C++ solution file
cat > solution.cpp << 'EOF'
#include <iostream>
using namespace std;

int main() {
    int a, b;
    cin >> a >> b;
    cout << a + b << endl;
    return 0;
}
EOF

# Submit the C++ solution
curl -X POST http://localhost:8000/api/submissions/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: multipart/form-data" \
  -F "problem=1" \
  -F "language=cpp" \
  -F "code_file=@solution.cpp"
```

**Compilation Error Response:**
```json
{
  "id": 44,
  "status": "COMPILATION_ERROR",
  "error": "solution.cpp:5:5: error: 'cin' was not declared in this scope\n    cin >> a >> b;\n    ^~~\n",
  "compilation_output": "solution.cpp:1:10: fatal error: iostream: No such file or directory\n #include <iostream>\n          ^~~~~~~~~~\ncompilation terminated."
}
```

### Example 4: Submit Java Solution

Java submissions must have a main class named `Solution`. The judge compiles with javac and runs with java.

**Java Solution:**
```java
// Save this as Solution.java
import java.util.Scanner;

public class Solution {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int a = sc.nextInt();
        int b = sc.nextInt();
        System.out.println(a + b);
        sc.close();
    }
}
```

**Submission Command:**
```bash
# Create the Java solution file
cat > Solution.java << 'EOF'
import java.util.Scanner;

public class Solution {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int a = sc.nextInt();
        int b = sc.nextInt();
        System.out.println(a + b);
        sc.close();
    }
}
EOF

# Submit the Java solution
curl -X POST http://localhost:8000/api/submissions/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: multipart/form-data" \
  -F "problem=1" \
  -F "language=java" \
  -F "code_file=@Solution.java"
```

### Example 5: List All Your Submissions

Retrieve a paginated list of all your submissions with filtering options.

```bash
# Get all submissions (default page size: 20)
curl -X GET http://localhost:8000/api/submissions/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"

# With pagination parameters
curl -X GET "http://localhost:8000/api/submissions/?page=2&page_size=50" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"

# Filter by problem
curl -X GET "http://localhost:8000/api/submissions/?problem=1" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"

# Filter by status
curl -X GET "http://localhost:8000/api/submissions/?status=ACCEPTED" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"

# Filter by language
curl -X GET "http://localhost:8000/api/submissions/?language=python" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

**Paginated Response:**
```json
{
  "count": 157,
  "next": "http://localhost:8000/api/submissions/?page=2",
  "previous": null,
  "results": [
    {
      "id": 42,
      "problem": {"id": 1, "title": "A + B"},
      "language": "python",
      "status": "ACCEPTED",
      "execution_time": 0.023,
      "created_at": "2024-01-15T10:30:00Z"
    },
    // ... more submissions
  ]
}
```

### Example 6: Get Problem Details

Retrieve detailed information about a specific problem including test cases.

```bash
curl -X GET http://localhost:8000/api/problems/1/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

**Detailed Response:**
```json
{
  "id": 1,
  "title": "A + B",
  "description": "Given two integers A and B, print their sum. This is a classic introductory problem in competitive programming.",
  "input_description": "The input consists of a single line containing two space-separated integers A and B. Both integers will be between 1 and 1000 inclusive.",
  "output_description": "Print a single integer: the sum of A and B.",
  "time_limit": 1.0,
  "memory_limit": 128,
  "difficulty": "beginner",
  "tags": ["math", "introductory"],
  "author": {"id": 1, "username": "admin"},
  "created_at": "2024-01-01T00:00:00Z",
  "testcases": [
    {
      "id": 1,
      "input_data": "3 5",
      "expected_output": "8",
      "is_sample": true
    },
    {
      "id": 2,
      "input_data": "100 200",
      "expected_output": "300",
      "is_sample": true
    },
    {
      "id": 3,
      "input_data": "1 1",
      "expected_output": "2",
      "is_sample": false
    }
  ],
  "submission_count": 1250,
  "accepted_count": 980,
  "acceptance_rate": 0.784
}
```

### Example 7: List All Available Problems

Browse the problem library with pagination and filtering.

```bash
# Get all problems
curl -X GET http://localhost:8000/api/problems/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"

# Filter by difficulty
curl -X GET "http://localhost:8000/api/problems/?difficulty=medium" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"

# Search by title
curl -X GET "http://localhost:8000/api/problems/?search=fibonacci" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"

# Filter by tag
curl -X GET "http://localhost:8000/api/problems/?tag=dynamic-programming" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### Example 8: Create a New Contest

Contest administrators can create contests with custom settings.

```bash
curl -X POST http://localhost:8000/api/contests/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Weekly Contest #1",
    "description": "Test your programming skills with these challenging problems! This contest features 5 problems of varying difficulty.",
    "start_time": "2024-02-01T10:00:00Z",
    "end_time": "2024-02-01T15:00:00Z",
    "problems": [1, 2, 3, 4, 5],
    "is_public": true,
    "penalty_time": 20
  }'
```

**Response:**
```json
{
  "id": 1,
  "title": "Weekly Contest #1",
  "description": "Test your programming skills with these challenging problems!",
  "start_time": "2024-02-01T10:00:00Z",
  "end_time": "2024-02-01T15:00:00Z",
  "status": "upcoming",
  "problem_count": 5,
  "participant_count": 0,
  "created_by": {"id": 1, "username": "admin"},
  "created_at": "2024-01-20T08:00:00Z"
}
```

### Example 9: Submit to a Contest

Contest submissions are tracked separately and affect the contest leaderboard.

```bash
curl -X POST http://localhost:8000/api/contests/1/submit/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: multipart/form-data" \
  -F "problem=1" \
  -F "language=python" \
  -F "code_file=@solution.py"
```

### Example 10: Get Contest Standings

View the real-time leaderboard for an active or completed contest.

```bash
curl -X GET http://localhost:8000/api/contests/1/standings/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

**Standings Response:**
```json
{
  "contest": {
    "id": 1,
    "title": "Weekly Contest #1",
    "status": "active",
    "time_remaining": "02:15:30"
  },
  "standings": [
    {
      "rank": 1,
      "user": {
        "id": 5,
        "username": "coder123",
        "country": "USA"
      },
      "score": 500,
      "problems_solved": 5,
      "total_penalty": 120,
      "problem_results": [
        {"problem_id": 1, "status": "ACCEPTED", "attempts": 1, "time": "00:05:30"},
        {"problem_id": 2, "status": "ACCEPTED", "attempts": 2, "time": "00:18:45"},
        {"problem_id": 3, "status": "ACCEPTED", "attempts": 1, "time": "00:32:10"},
        {"problem_id": 4, "status": "ACCEPTED", "attempts": 3, "time": "01:15:20"},
        {"problem_id": 5, "status": "ACCEPTED", "attempts": 1, "time": "01:48:55"}
      ]
    },
    {
      "rank": 2,
      "user": {
        "id": 10,
        "username": "pythonista",
        "country": "India"
      },
      "score": 450,
      "problems_solved": 4,
      "total_penalty": 85,
      "problem_results": [
        {"problem_id": 1, "status": "ACCEPTED", "attempts": 1, "time": "00:03:20"},
        {"problem_id": 2, "status": "ACCEPTED", "attempts": 1, "time": "00:12:30"},
        {"problem_id": 3, "status": "ACCEPTED", "attempts": 2, "time": "00:45:15"},
        {"problem_id": 4, "status": "ACCEPTED", "attempts": 1, "time": "01:04:10"},
        {"problem_id": 5, "status": "WRONG_ANSWER", "attempts": 3, "time": null}
      ]
    }
  ],
  "last_updated": "2024-02-01T12:45:00Z"
}
```

---

## 🏗 Architecture

### High-Level System Architecture

The mini-quera platform follows a microservices-inspired architecture that separates concerns between the web application, background processing, and code execution components. This separation enables independent scaling, improved fault isolation, and easier maintenance.

**Request Flow Through the System:**

When a user submits code through the web interface or API, the request first reaches the Django application running behind a load balancer. Django authenticates the request, validates the submission data, and creates a submission record in the database with PENDING status. Instead of executing the code directly (which would block the web request), Django publishes a message to RabbitMQ containing the submission ID and metadata.

The Celery worker cluster continuously monitors the submission queue. When a worker becomes available, it claims the submission, updates its status to RUNNING, and forwards it to the judge worker pool. Judge workers are specialized processes that create isolated Docker containers, copy the submitted code, compiles it if necessary, and runs it against test cases. Each test case runs with strict time and memory limits enforced by cgroups.

After all test cases complete, the judge worker aggregates results, determines the final verdict, and publishes the result back to RabbitMQ. The Celery worker receives this result, updates the submission record in the database, and triggers any post-processing like plagiarism analysis or contest ranking updates. The user can then query the submission status endpoint to see their verdict.

### Component Interaction Diagram

```
                                    ┌─────────────────┐
                                    │   Load Balancer │
                                    │      (ALB)      │
                                    └────────┬────────┘
                                             │
                                    ┌────────▼────────┐
                                    │    Ingress      │
                                    │   Controller    │
                                    └────────┬────────┘
                                             │
              ┌──────────────────────────────┼──────────────────────────────┐
              │                              │                              │
              │                    ┌─────────▼──────────┐                   │
              │                    │   Django App       │                   │
              │                    │   (Gunicorn)       │                   │
              │                    │   Replicas: 3-5    │                   │
              │                    └─────────┬──────────┘                   │
              │                              │                              │
              │         ┌────────────────────┼────────────────────┐         │
              │         │                    │                    │         │
              │         ▼                    ▼                    ▼         │
              │  ┌──────────────┐   ┌──────────────┐   ┌──────────────┐    │
              │  │    Celery    │   │    Celery    │   │    Judge     │    │
              │  │   Worker 1   │   │   Worker 2   │   │   Workers    │    │
              │  │              │   │              │   │   (3-6)      │    │
              │  └──────┬───────┘   └──────┬───────┘   └──────┬───────┘    │
              │         │                  │                  │            │
              └─────────┼──────────────────┼──────────────────┼────────────┘
                        │                  │                  │
                        ▼                  ▼                  ▼
               ┌─────────────────────────────────────────────────────────┐
               │                      Message Broker                      │
               │                      RabbitMQ Cluster                    │
               └─────────────────────────────────────────────────────────┘
                        │                  │                  │
                        ▼                  ▼                  ▼
               ┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐
               │   PostgreSQL    │ │     Redis       │ │  Docker Daemon  │
               │      (RDS)      │ │  (ElastiCache)  │ │  (Judge Only)   │
               └─────────────────┘ └─────────────────┘ └─────────────────┘
```

### Detailed Judging Pipeline

The judging process is the heart of mini-quera, transforming submitted code into evaluated results through a carefully orchestrated pipeline.

**Phase 1: Submission Reception**
The journey begins when code arrives at the Django API. The framework validates authentication tokens, checks rate limits, and ensures the user has permission to submit to the specified problem. The submission data undergoes validation: the code must not exceed size limits, the language must be supported, and the problem must exist and be accessible. Once validated, Django creates a database record capturing the submission metadata including user ID, problem ID, language, and timestamp. The initial status is set to PENDING.

**Phase 2: Queue Publication**
With the submission recorded, Django publishes a message to RabbitMQ's submission queue. The message contains the submission ID and essential metadata needed for judging. RabbitMQ acknowledges receipt and persists the message, ensuring it survives broker restarts. This decoupling means the web application can respond to the user immediately without waiting for code execution.

**Phase 3: Worker Acquisition**
Celery workers continuously poll the submission queue using a competitive consumer pattern. When a worker becomes available (not currently judging another submission), it claims the next message. RabbitMQ implements fair dispatch, ensuring busy workers don't receive additional work until they complete their current task. The worker updates the submission status to RUNNING, signaling to the user that judging has begun.

**Phase 4: Container Creation**
The judge worker receives the submission details and initiates container creation. It pulls the appropriate base image for the submission's programming language, ensuring the execution environment matches the expected compiler and library versions. The worker creates a fresh container with strict resource limits: CPU time capped at the problem's time limit, memory restricted to the problem's memory limit, and network access disabled. A temporary directory is mounted into the container for code and test data.

**Phase 5: Code Execution**
The submitted code is written to the container's filesystem. For compiled languages (C++, Java), the worker invokes the compiler with appropriate flags. Compilation errors are captured and returned immediately. For successful compilations, and for interpreted languages, the worker executes the code against each test case sequentially. Standard input is fed from the test case's input data, and standard output is captured for comparison. The execution is monitored for time limit violations (killed if exceeded) and memory limit violations (detected via cgroup metrics).

**Phase 6: Result Aggregation**
After all test cases complete, the judge worker compares captured outputs against expected outputs. Exact string matching determines correctness, with special handling for trailing whitespace and newlines. The worker aggregates individual test case results into a final verdict: all correct means ACCEPTED, any incorrect means WRONG_ANSWER, time limit exceeded on any test case means TLE, and so on. Execution statistics including total time and peak memory usage are recorded.

**Phase 7: Result Publication**
The judge worker publishes the result back to RabbitMQ, including the verdict, execution statistics, and detailed per-test-case information. The Celery worker receives this result, updates the submission record in the database, and makes the result available through the API. If the submission was part of a contest, the contest standings are recalculated. Plagiarism detection may analyze the submission in a background task.

---

## 🧑‍💻 Development

### Project Structure Deep Dive

Understanding the codebase organization accelerates development and helps you locate relevant code quickly. The project follows Django conventions while incorporating modern software architecture patterns.

**Core Application Directories:**

The `accounts/` directory contains the custom user model extending Django's AbstractUser, adding role-based access control with student, teacher, and admin roles. Authentication backends, permission classes, and user-related serializers live here. The app handles registration, login, password reset, and profile management.

The `problems/` directory houses the problem management system. Models define Problem and TestCase entities with relationships for contests and lessons. Views provide CRUD operations through the REST API. Serializers handle validation and representation of problem data including test cases.

The `submissions/` directory manages the code submission lifecycle. The Submission model tracks code, language, status, and execution results. Signals trigger the judging pipeline when new submissions are created. The API provides submission creation, status checking, and history retrieval.

The `judge/` directory contains the code execution engine. Tasks define the judging workflow executed by Celery workers. Utilities handle container creation, code compilation, execution, and result comparison. Security measures prevent container escape and resource abuse.

The `contests/` directory implements contest management. Models represent contests with time bounds and problem sets. The ContestSubmission model tracks participant submissions separately from the global submission table. Views calculate real-time standings and handle contest-specific submission logic.

The `plagiarism/` directory provides code similarity detection. Utilities parse source code into comparable representations, calculate similarity scores, and flag suspicious submissions. The system integrates with the submission pipeline to automatically analyze new submissions.

The `lms/` directory contains Learning Management System features. Models define Classes, Lessons, and LessonProblems for organizing educational content. Views handle enrollment, progress tracking, and lesson management.

The `core/` directory holds project-wide utilities. Celery configuration, signal definitions, and shared helpers live here. This is the glue that connects different components of the application.

### Running Tests Comprehensive Guide

Testing is critical for maintaining code quality and preventing regressions. mini-quera includes a comprehensive test suite covering unit tests, integration tests, and end-to-end tests.

```bash
# Run the complete test suite
python manage.py test

# Run tests with verbose output
python manage.py test --verbosity=2

# Run tests for a specific app
python manage.py test submissions

# Run tests for a specific test class
python manage.py test submissions.tests.test_api.TestSubmissionAPI

# Run tests matching a pattern
python manage.py test --pattern="test_*.py"

# Run tests and generate coverage report
pytest --cov=. --cov-report=html --cov-report=term

# View coverage report in browser
open htmlcov/index.html
```

**Test Organization:**

Tests are organized alongside the code they test. Each app has a `tests.py` file (or `tests/` directory for larger apps) containing test cases. Unit tests verify individual functions and methods in isolation. Integration tests verify interactions between components like API endpoints and database operations. End-to-end tests simulate complete user workflows like submitting code and receiving results.

**Writing New Tests:**

When adding new features, always include tests. Follow the Arrange-Act-Assert pattern: arrange test data, act by calling the code under test, and assert expected outcomes. Use Django's test client for API tests and factories for creating test data.

### Code Style and Quality

Consistent code style improves readability and maintainability. mini-quera uses automated tools to enforce style guidelines.

```bash
# Format code with Black (opinionated formatter)
black .

# Sort imports with isort
isort .

# Check code style with flake8
flake8 accounts/ contests/ problems/ submissions/

# Run pylint for detailed code analysis
pylint accounts/ contests/ problems/

# Check for security issues with bandit
bandit -r .
```

**Style Guidelines:**
- Follow PEP 8 for Python code style
- Use Black's default line length of 88 characters
- Write docstrings for all public functions and classes
- Use type hints for function parameters and return values
- Keep functions focused and under 50 lines when possible
- Name variables and functions descriptively

---

## 🚢 Deployment

### Production Deployment on AWS EKS

Deploying mini-quera to production requires careful planning and execution. This guide walks through deploying to Amazon EKS with all supporting infrastructure.

**Prerequisites:**
- AWS account with appropriate permissions
- Terraform installed and configured
- kubectl and Helm installed
- Docker images built and pushed to ECR

**Step 1: Provision Infrastructure**

Navigate to the Terraform directory and initialize the working directory. Terraform downloads required providers and prepares for deployment.

```bash
cd infrastructure/terraform
terraform init
```

Review the execution plan to understand what resources will be created. Terraform shows a detailed preview of all changes.

```bash
terraform plan -var="environment=prod" -out=tfplan
terraform show tfplan
```

Apply the configuration to create all infrastructure resources. This process takes 15-20 minutes as EKS cluster creation is involved.

```bash
terraform apply tfplan
```

Terraform outputs important values like the EKS cluster endpoint, RDS connection string, and ElastiCache endpoint. Save these for the next steps.

**Step 2: Configure Kubernetes Access**

Update your kubeconfig to connect to the new EKS cluster.

```bash
aws eks update-kubeconfig --name miniquera-eks --region us-east-1
kubectl cluster-info
```

**Step 3: Deploy Application with Helm**

Navigate to the Helm chart directory and deploy with production values.

```bash
cd ../helm
helm install miniquera ./miniquera \
  --namespace miniquera \
  --create-namespace \
  -f values-production.yaml \
  --set database.host=$(terraform output -raw rds_endpoint) \
  --set django.secretKey=$(openssl rand -hex 50)
```

**Step 4: Verify Deployment**

Check that all pods are running and healthy.

```bash
kubectl get pods -n miniquera
kubectl get services -n miniquera
kubectl get ingress -n miniquera
```

**Step 5: Configure DNS**

Update your DNS records to point to the load balancer created by the ingress controller.

```bash
kubectl get ingress miniquera -n miniquera -o jsonpath='{.status.loadBalancer.ingress[0].hostname}'
```

Create a CNAME record in your DNS provider pointing your domain to this hostname.

---

## 📊 Monitoring

### Prometheus Metrics Deep Dive

mini-quera exposes comprehensive metrics for monitoring system health and performance. Prometheus scrapes these metrics and stores them for querying and alerting.

**Key Metrics Categories:**

**Application Metrics:**
- `http_requests_total`: Total HTTP requests by endpoint, method, and status code
- `http_request_duration_seconds`: Request latency histogram
- `django_db_query_duration_seconds`: Database query latency
- `submission_queue_length`: Current number of pending submissions
- `submission_judging_duration_seconds`: Time from submission to verdict

**Infrastructure Metrics:**
- `container_cpu_usage_seconds`: CPU consumption by container
- `container_memory_usage_bytes`: Memory consumption by container
- `kube_pod_status_phase`: Pod lifecycle status
- `kube_deployment_status_replicas`: Deployment replica counts

**Business Metrics:**
- `submissions_total`: Total submissions over time
- `submissions_by_language`: Submissions grouped by programming language
- `submissions_by_verdict`: Submissions grouped by verdict (AC, WA, TLE, etc.)
- `active_contests`: Number of currently active contests
- `active_users`: Number of users submitting code

**Example PromQL Queries:**

```promql
# Submission rate over the last 5 minutes
rate(submissions_total[5m])

# 95th percentile judging latency
histogram_quantile(0.95, rate(submission_judging_duration_seconds_bucket[5m]))

# Error rate (5xx responses)
sum(rate(http_requests_total{status=~"5.."}[5m])) / sum(rate(http_requests_total[5m]))

# Queue depth trend
submission_queue_length

# Submissions by language (last hour)
sum(increase(submissions_by_language[1h])) by (language)
```

### Grafana Dashboards

Pre-configured dashboards provide at-a-glance visibility into system health:

**System Overview Dashboard:**
Shows cluster-wide metrics including total pods, CPU and memory utilization, network throughput, and storage usage. Includes panels for node health and any resource constraints.

**Application Performance Dashboard:**
Displays request rates, response latencies, error rates, and throughput. Breaks down metrics by endpoint to identify slow or problematic routes.

**Submission Pipeline Dashboard:**
Tracks the judging pipeline from submission to verdict. Shows queue depths, processing rates, verdict distributions, and average judging times.

**Contest Monitoring Dashboard:**
During active contests, shows submission volume, participant activity, and system load. Helps identify if additional judge workers are needed.

---

## 🤝 Contributing

We welcome contributions from the community! Whether you're fixing a typo in documentation, adding a new feature, or improving performance, your help is appreciated.

### How to Contribute

**1. Find an Issue**
Browse the issue tracker for bugs, feature requests, or improvements. Look for issues labeled "good first issue" if you're new to the project. If you've identified a problem not yet tracked, create a new issue with a clear description.

**2. Fork and Clone**
Fork the repository on GitHub, then clone your fork locally. Create a new branch for your work, naming it descriptively (e.g., `fix/submission-timeout-bug` or `feature/java-17-support`).

**3. Make Changes**
Implement your changes following the project's coding conventions. Write tests for new functionality and ensure existing tests pass. Update documentation if your changes affect user-facing behavior.

**4. Test Thoroughly**
Run the full test suite to ensure your changes don't break existing functionality. Test manually in a development environment to verify the changes work as expected.

**5. Submit a Pull Request**
Push your branch to your fork and open a pull request. Fill out the pull request template with a clear description of what you've changed and why. Link to any related issues.

**6. Address Feedback**
Maintainers will review your pull request and may suggest improvements. Be responsive to feedback and make requested changes. Once approved, your contribution will be merged.

### Code of Conduct

We're committed to providing a welcoming and inclusive community. All contributors must follow our code of conduct:

- Use welcoming and inclusive language
- Be respectful of differing viewpoints and experiences
- Gracefully accept constructive criticism
- Focus on what's best for the community
- Show empathy towards other community members

---

## 📄 License

This project is licensed under the MIT License, which means you're free to use, modify, and distribute this software for any purpose. See the [LICENSE](LICENSE) file for the complete license text.

**What This Means for You:**
- ✅ Use mini-quera for personal or commercial projects
- ✅ Modify the source code to fit your needs
- ✅ Distribute copies of the original or modified software
- ✅ Use the code as a starting point for your own projects
- ⚠️ Include the original license and copyright notice in distributions
- ⚠️ The software is provided "as is" without warranty

---

## 🙏 Acknowledgments

mini-quera builds upon the excellent work of many open-source projects and communities:

- **Django** - The web framework for perfectionists with deadlines
- **Django REST Framework** - Powerful toolkit for building Web APIs
- **Celery** - Simple, flexible, and reliable distributed task queue
- **Docker** - Empowering app development with containers
- **Kubernetes** - Production-grade container orchestration
- **Prometheus** - Systems monitoring and alerting toolkit
- **Grafana** - Analytics and interactive visualization web application

We're grateful to the maintainers and contributors of these projects whose work makes mini-quera possible.

---

<div align="center">

**Built with ❤️ by the Dwin Gharibi**

[🔝 Back to Top](#-mini-quera---online-judge-system)

</div>
