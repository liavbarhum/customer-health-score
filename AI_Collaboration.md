# AI Collaboration Evidence

## How AI was used
- Architecture planning (stack selection)
- Implementation scaffolding for backend, frontend, Docker setup
- Debugging Dockerfile context issues and PYTHONPATH imports
- Writing and expanding tests to reach 80%+ coverage
- Step-by-step explanations for setup, seeding, and test execution

## Iterations
- Resolved Docker build context errors in backend/frontend
- Changed DB port mapping to avoid conflicts
- Increased coverage from ~53% to 82%

## Quality of Outcomes
- Health score factors aligned with SaaS metrics (logins, adoption, tickets, payments, API usage)
- Comprehensive test coverage on both business logic and REST APIs
- Docker Compose provides reproducible environment

## Evidence

Throughout the development process, AI assistance was used iteratively to guide, debug, and improve the system.  
Key documented interactions include:

- **Agent design**: brainstorming and structuring the project into backend, frontend, database, and Dockerized deployment.  
- **Program implementation**: writing the FastAPI backend, React frontend, PostgreSQL schema, and Docker Compose configuration.  
- **Bug fixing**: resolving issues such as `ModuleNotFoundError: app`, Docker build context errors, port conflicts, and missing dependencies (`react`, `npm`).  
- **Improvements**: gradually increasing test coverage (from ~53% to 82%), adding seed data, configuring `.gitignore`, and setting up CI-like testing with pytest + coverage.  
- **Documentation**: generating `README.md`, `Architecture.md`, `AI_Collaboration.md`, and `Deployment_Guide.md` with clear steps, as well as guidance on what screenshots to provide.

