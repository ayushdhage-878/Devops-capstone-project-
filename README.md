# Accounts Microservice

[![CI Build](https://github.com/ayushdhage-878/Devops-capstone-project-/actions/workflows/ci-build.yaml/badge.svg?branch=cd-pipeline)](https://github.com/ayushdhage-878/Devops-capstone-project-/actions/workflows/ci-build.yaml)

[![Python 3.9](https://img.shields.io/badge/Python-3.9-green.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-REST%20API-blue.svg)](https://flask.palletsprojects.com/)
[![Docker](https://img.shields.io/badge/Docker-Containerized-blue.svg)](https://www.docker.com/)
[![Kubernetes](https://img.shields.io/badge/OpenShift-Deployed-red.svg)](https://www.redhat.com/en/technologies/cloud-computing/openshift)

## Project Overview

The Accounts Microservice is a RESTful API application developed as part of the IBM DevOps and Software Engineering Professional Certificate Capstone Project.

The application provides account management functionality through REST API endpoints. It uses Python, Flask and PostgreSQL, with automated testing, continuous integration and containerized deployment.

## Features

- Create new accounts.
- Retrieve individual account details.
- List all accounts.
- Update existing account information.
- Delete accounts.
- Health-check endpoint.
- Automated unit testing.
- Code quality checks using Flake8.
- Continuous Integration using GitHub Actions.
- Container image creation using Docker and Buildah.
- Deployment to OpenShift using a Tekton CD pipeline.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python 3.9 |
| Backend Framework | Flask |
| Database | PostgreSQL |
| API Architecture | REST |
| Testing | Nose |
| Code Coverage | Coverage |
| Code Quality | Flake8, Pylint |
| Containerization | Docker |
| CI | GitHub Actions |
| CD | Tekton |
| Deployment | OpenShift / Kubernetes |

## REST API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Application index |
| GET | `/health` | Health check |
| POST | `/accounts` | Create an account |
| GET | `/accounts` | List all accounts |
| GET | `/accounts/{id}` | Retrieve an account |
| PUT | `/accounts/{id}` | Update an account |
| DELETE | `/accounts/{id}` | Delete an account |

## Project Structure

```text
.
├── service/
│   ├── common/
│   ├── config.py
│   ├── models.py
│   └── routes.py
├── tests/
│   ├── factories.py
│   ├── test_cli_commands.py
│   ├── test_models.py
│   └── test_routes.py
├── deploy/
│   ├── deployment.yaml
│   └── service.yaml
├── tekton/
│   ├── pipeline.yaml
│   ├── tasks.yaml
│   └── pvc.yaml
├── .github/
│   └── workflows/
│       └── ci-build.yaml
├── Dockerfile
├── requirements.txt
├── setup.cfg
└── README.md
```

## Installation and Setup

Clone the repository:

```bash
git clone https://github.com/ayushdhage-878/Devops-capstone-project-.git
cd