<h1>Project Features/Functionalities:</h1><br>
<strong>User Service</strong> - Manage user profiles with name and email (Flask + PostgreSQL).

<strong>Product Service</strong> - Handle product catalog with names and pricing (Node.js + MongoDB)

<strong>Order Service</strong> - Create and track customer orders linked to users and products (Flask + PostgreSQL)

<strong>Containerized Deployment</strong> - Docker containers for all services with docker-compose orchestration

<strong>Multi-Database Support</strong> - PostgreSQL for relational data (users, orders) and MongoDB for product catalog

<strong>Service Communication</strong> - Services run on separate ports (5001, 5002, 5003) for independent scaling

<strong>Database Health Checks</strong> - PostgreSQL services include health checks to ensure readiness before dependent services start