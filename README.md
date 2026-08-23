# Inventory API

A RESTful Inventory API built with **Python, FastAPI, SQLAlchemy,
PyMySQL, and MySQL**.

The API allows a client to fetch inventory details purchased between two
dates. The project follows a layered architecture with separate **Route,
Service, Repository, Schema, Model, and Database** layers.

------------------------------------------------------------------------

## Table of Contents

-   [Project Overview](#project-overview)
-   [Features](#features)
-   [Technology Stack](#technology-stack)
-   [Architecture](#architecture)
-   [Project Structure](#project-structure)
-   [Database Design](#database-design)
-   [API Endpoint](#api-endpoint)
-   [Request and Response](#request-and-response)
-   [Environment Configuration](#environment-configuration)
-   [Installation](#installation)
-   [Database Setup](#database-setup)
-   [Running the Application](#running-the-application)
-   [Swagger Documentation](#swagger-documentation)
-   [Testing the API](#testing-the-api)
-   [Application Flow](#application-flow)
-   [Layer Responsibilities](#layer-responsibilities)
-   [Error Handling](#error-handling)
-   [Security Considerations](#security-considerations)
-   [Design Decisions](#design-decisions)
-   [Future Improvements](#future-improvements)
-   [Troubleshooting](#troubleshooting)

------------------------------------------------------------------------

## Project Overview

The Inventory API was designed for a client that needs to retrieve
inventory records within a specified date range.

The system contains two database tables:

1.  `Inventory`
2.  `InventoryDetails`

The `InventoryDetails.inventory_id` column is a foreign key referencing
`Inventory.id`.

The main API accepts:

-   `fromDate`
-   `toDate`

and returns inventory information whose purchase date falls within that
range.

### Example

Request:

``` text
GET /api/inventory/details?fromDate=2026-01-01&toDate=2026-06-30
```

Response:

``` json
[
  {
    "inventoryId": 1,
    "purchaseDate": "2026-01-15",
    "cost": 50000.00,
    "details": "Laptop Inventory"
  },
  {
    "inventoryId": 2,
    "purchaseDate": "2026-05-20",
    "cost": 75000.00,
    "details": "Server Inventory"
  }
]
```

------------------------------------------------------------------------

## Features

-   RESTful GET endpoint for inventory retrieval
-   Fetch inventory between two dates
-   MySQL relational database
-   Foreign-key relationship between inventory tables
-   SQL JOIN for combining inventory and inventory details
-   Parameterized SQL query
-   `.env` based configuration
-   Pydantic response validation
-   Automatic request validation using FastAPI
-   Service-layer business validation
-   Repository pattern for database access
-   Automatic Swagger/OpenAPI documentation
-   Database session cleanup using FastAPI dependencies
-   Layered architecture for maintainability and testability

------------------------------------------------------------------------

## Technology Stack

  Technology      Purpose
  --------------- ------------------------------------
  Python          Application programming language
  FastAPI         REST API framework
  Uvicorn         ASGI server
  SQLAlchemy      Database engine/session management
  PyMySQL         MySQL database driver
  MySQL           Relational database
  Pydantic        Request/response validation
  python-dotenv   Loading configuration from `.env`

------------------------------------------------------------------------

# Architecture

The application follows a layered architecture.

``` text
                     Client
                       |
                       | HTTP GET
                       v
              +-------------------+
              |   FastAPI Route   |
              |    Controller     |
              +---------+---------+
                        |
                        v
              +-------------------+
              | Inventory Service |
              | Business Logic    |
              +---------+---------+
                        |
                        v
              +-------------------+
              |    Repository     |
              |    SQL / DB       |
              +---------+---------+
                        |
                        v
              +-------------------+
              |       MySQL       |
              |                   |
              | Inventory         |
              | InventoryDetails  |
              +-------------------+
```

### Why this architecture?

The application separates responsibilities instead of putting API
handling, business logic, and SQL queries into one function.

This provides:

-   **Separation of concerns**
-   **Single Responsibility Principle**
-   Easier testing
-   Easier maintenance
-   Easier future extension
-   Database logic isolated from API logic
-   Business rules isolated from HTTP handling

For example:

-   A database query change should primarily affect the Repository.
-   A business-rule change should primarily affect the Service.
-   An API path or HTTP response change should primarily affect the
    Route.
-   A response format change should primarily affect the Schema.

------------------------------------------------------------------------

# Project Structure

``` text
inventory-api/
│
├── .env
├── .gitignore
├── requirements.txt
├── main.py
├── database.py
│
├── models/
│   ├── __init__.py
│   ├── inventory.py
│   └── inventory_details.py
│
├── repositories/
│   └── inventory_repository.py
│
├── services/
│   └── inventory_service.py
│
├── schemas/
│   └── inventory_schema.py
│
└── routes/
    └── inventory_routes.py
```

### Screenshots Directory

```text
screenshots/
├── 01-mysql-database.png
├── 02-swagger-endpoint.png
├── 03-success-response.png
└── 04-invalid-date-range.png
```

## File Responsibilities

### `main.py`

Creates the FastAPI application and registers the API router.

### `database.py`

Handles:

-   `.env` configuration
-   SQLAlchemy engine creation
-   database session creation
-   database session lifecycle

### `models/`

Contains SQLAlchemy ORM models representing database tables.

### `repositories/`

Contains database access logic and SQL queries.

### `services/`

Contains business logic and validation.

### `schemas/`

Contains Pydantic models defining API response structures.

### `routes/`

Contains API endpoints and HTTP-specific logic.

### `.env`

Stores database configuration and secrets locally.

### `requirements.txt`

Contains Python dependencies required to run the application.

------------------------------------------------------------------------

# Database Design

## Database

``` sql
CREATE DATABASE inventory_db;
```

The application uses the `inventory_db` database.

------------------------------------------------------------------------

## Inventory Table

``` sql
CREATE TABLE Inventory (
    id INT PRIMARY KEY AUTO_INCREMENT,
    purchase_dt DATE NOT NULL,
    cost DECIMAL(10, 2) NOT NULL
);
```

### Columns

  Column          Type            Description
  --------------- --------------- ---------------------------------------
  `id`            INT             Primary key
  `purchase_dt`   DATE            Date on which inventory was purchased
  `cost`          DECIMAL(10,2)   Cost of the inventory

------------------------------------------------------------------------

## InventoryDetails Table

``` sql
CREATE TABLE InventoryDetails (
    id INT PRIMARY KEY AUTO_INCREMENT,
    inventory_id INT NOT NULL,
    inventory_details VARCHAR(255),
    FOREIGN KEY (inventory_id) REFERENCES Inventory(id)
);
```

### Columns

  Column                Type           Description
  --------------------- -------------- ----------------------------------------
  `id`                  INT            Primary key
  `inventory_id`        INT            Foreign key referencing `Inventory.id`
  `inventory_details`   VARCHAR(255)   Description of the inventory

------------------------------------------------------------------------

## Relationship

The relationship is:

``` text
Inventory
    |
    | 1
    |
    |--------------------<
                         |
                  InventoryDetails
```

More specifically:

``` text
Inventory.id
     ^
     |
     |
InventoryDetails.inventory_id
```

For example:

``` text
Inventory

id = 1
purchase_dt = 2026-01-15
cost = 50000

        |
        | inventory_id = 1
        v

InventoryDetails

id = 1
inventory_id = 1
inventory_details = "Laptop Inventory"
```

------------------------------------------------------------------------

# Sample Data

## Inventory

``` sql
INSERT INTO Inventory (purchase_dt, cost)
VALUES
('2026-01-15', 50000),
('2026-05-20', 75000),
('2026-08-10', 90000),
('2025-12-05', 45000);
```

## InventoryDetails

``` sql
INSERT INTO InventoryDetails (inventory_id, inventory_details)
VALUES
(1, 'Laptop Inventory'),
(2, 'Server Inventory'),
(3, 'Networking Equipment'),
(4, 'Desktop Inventory');
```

------------------------------------------------------------------------

# API Endpoint

## Get Inventory Details

### Endpoint

``` http
GET /api/inventory/details
```

### Query Parameters

  Parameter    Type   Required   Description
  ------------ ------ ---------- ------------------------
  `fromDate`   date   Yes        Starting purchase date
  `toDate`     date   Yes        Ending purchase date

### Example

``` http
GET /api/inventory/details?fromDate=2026-01-01&toDate=2026-06-30
```

------------------------------------------------------------------------

# Request and Response

## Successful Request

``` http
GET /api/inventory/details?fromDate=2026-01-01&toDate=2026-06-30
```

## Successful Response

HTTP status:

``` text
200 OK
```

Response:

``` json
[
  {
    "inventoryId": 1,
    "purchaseDate": "2026-01-15",
    "cost": 50000.00,
    "details": "Laptop Inventory"
  },
  {
    "inventoryId": 2,
    "purchaseDate": "2026-05-20",
    "cost": 75000.00,
    "details": "Server Inventory"
  }
]
```

Only records with purchase dates between the requested dates are
returned.

------------------------------------------------------------------------

# Environment Configuration

The project uses a `.env` file so that database credentials are not
hardcoded in Python source code.

Create a `.env` file in the project root:

``` env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=inventory_db
```

Replace:

``` text
your_mysql_password
```

with the password for your local MySQL user.

## Why use `.env`?

Hardcoding credentials like this is discouraged:

``` python
DB_PASSWORD = "myPassword123"
```

Instead, the application loads the value from `.env`.

This makes it easier to:

-   Keep secrets outside source code
-   Use different configurations for different environments
-   Avoid accidentally committing credentials to Git
-   Change database credentials without modifying Python code

------------------------------------------------------------------------

# `.gitignore`

The `.env` file should never be committed to Git.

Recommended `.gitignore`:

``` gitignore
venv/
.env
__pycache__/
*.pyc
```

------------------------------------------------------------------------

# Installation

## 1. Clone or create the project

Navigate to the project directory:

``` bash
cd inventory-api
```

------------------------------------------------------------------------

## 2. Create a virtual environment

Windows:

``` powershell
python -m venv venv
```

Activate it:

``` powershell
venv\Scripts\activate
```

------------------------------------------------------------------------

## 3. Install dependencies

``` bash
pip install -r requirements.txt
```

If installing manually:

``` bash
pip install fastapi uvicorn sqlalchemy pymysql python-dotenv
```

------------------------------------------------------------------------

# Database Setup

Make sure MySQL 8.0 is installed and running.

On Windows, the MySQL service should normally appear as:

``` text
MySQL80
```

Make sure its status is:

``` text
Running
```

------------------------------------------------------------------------

## Create Database

Open MySQL:

``` bash
mysql -h localhost -P 3306 -u root -p
```

Then:

``` sql
CREATE DATABASE inventory_db;
USE inventory_db;
```

------------------------------------------------------------------------

## Create Tables

``` sql
CREATE TABLE Inventory (
    id INT PRIMARY KEY AUTO_INCREMENT,
    purchase_dt DATE NOT NULL,
    cost DECIMAL(10, 2) NOT NULL
);
```

``` sql
CREATE TABLE InventoryDetails (
    id INT PRIMARY KEY AUTO_INCREMENT,
    inventory_id INT NOT NULL,
    inventory_details VARCHAR(255),
    FOREIGN KEY (inventory_id)
        REFERENCES Inventory(id)
);
```

------------------------------------------------------------------------

## Insert Test Data

``` sql
INSERT INTO Inventory (purchase_dt, cost)
VALUES
('2026-01-15', 50000),
('2026-05-20', 75000),
('2026-08-10', 90000),
('2025-12-05', 45000);
```

``` sql
INSERT INTO InventoryDetails (inventory_id, inventory_details)
VALUES
(1, 'Laptop Inventory'),
(2, 'Server Inventory'),
(3, 'Networking Equipment'),
(4, 'Desktop Inventory');
```

------------------------------------------------------------------------

# Running the Application

Make sure the virtual environment is active:

``` powershell
venv\Scripts\activate
```

Start the FastAPI server:

``` powershell
uvicorn main:app --reload
```

The server should start at:

``` text
http://127.0.0.1:8000
```

The `--reload` option automatically restarts the development server when
Python source files change.

For production deployments, a development reload server should not be
used.

------------------------------------------------------------------------

# Swagger Documentation

FastAPI automatically generates interactive API documentation.

Open:

``` text
http://127.0.0.1:8000/docs
```

You should see:

``` text
Inventory API

GET /api/inventory/details
```

Click:

``` text
Try it out
```

Enter:

``` text
fromDate: 2026-01-01
toDate: 2026-06-30
```

Then click:

``` text
Execute
```

------------------------------------------------------------------------

# Screenshots

The following screenshots demonstrate the working of the Inventory API, from the database setup to successful API execution and input validation.

## 1. MySQL Database

This screenshot shows the `inventory_db` database, the `Inventory` and `InventoryDetails` tables, and sample records.

![MySQL Database](screenshots/01-mysql-database.png)

> **Screenshot:** `screenshots/01-mysql-database.png`

---

## 2. Swagger API Endpoint

This screenshot shows the FastAPI Swagger UI with the `GET /api/inventory/details` endpoint and its `fromDate` and `toDate` parameters.

![Swagger API Endpoint](screenshots/02-swagger-endpoint.png)

> **Screenshot:** `screenshots/02-swagger-endpoint.png`

---

## 3. Successful API Response

This screenshot shows a successful request for the date range `2026-01-01` to `2026-06-30`, returning the matching inventory records with an HTTP `200 OK` response.

![Successful API Response](screenshots/03-success-response.png)

> **Screenshot:** `screenshots/03-success-response.png`

---

## 4. Invalid Date Range

This screenshot demonstrates input validation when `fromDate` is later than `toDate`. The API returns an HTTP `400 Bad Request` response with an appropriate error message.

![Invalid Date Range](screenshots/04-invalid-date-range.png)

> **Screenshot:** `screenshots/04-invalid-date-range.png`

---

# Testing the API

## Test Case 1 --- Valid Date Range

Request:

``` text
GET /api/inventory/details?fromDate=2026-01-01&toDate=2026-06-30
```

Expected:

``` text
200 OK
```

Expected records:

``` text
2026-01-15
2026-05-20
```

------------------------------------------------------------------------

## Test Case 2 --- Full Year

Request:

``` text
GET /api/inventory/details?fromDate=2026-01-01&toDate=2026-12-31
```

Expected records:

``` text
2026-01-15
2026-05-20
2026-08-10
```

------------------------------------------------------------------------

## Test Case 3 --- Date Range With No Records

Request:

``` text
GET /api/inventory/details?fromDate=2024-01-01&toDate=2024-12-31
```

Expected response:

``` json
[]
```

HTTP status:

``` text
200 OK
```

An empty result is not an error; it means no inventory was purchased
during that period.

------------------------------------------------------------------------

## Test Case 4 --- Invalid Date Range

Request:

``` text
GET /api/inventory/details?fromDate=2026-06-30&toDate=2026-01-01
```

Expected:

``` text
400 Bad Request
```

Response:

``` json
{
  "detail": "fromDate cannot be greater than toDate"
}
```

------------------------------------------------------------------------

## Test Case 5 --- Invalid Date Format

Request:

``` text
GET /api/inventory/details?fromDate=abc&toDate=2026-06-30
```

FastAPI automatically validates the date parameter.

An invalid date format results in a client validation error rather than
reaching the repository.

------------------------------------------------------------------------

# Application Flow

For the request:

``` text
GET /api/inventory/details?fromDate=2026-01-01&toDate=2026-06-30
```

the following happens.

## 1. Client sends request

``` text
Client
   |
   | GET request
   v
FastAPI
```

------------------------------------------------------------------------

## 2. Route receives request

The route:

``` text
routes/inventory_routes.py
```

receives:

``` text
fromDate = 2026-01-01
toDate   = 2026-06-30
```

FastAPI converts the query parameters into Python `date` objects.

------------------------------------------------------------------------

## 3. Database session is provided

The route uses:

``` python
db: Session = Depends(get_db)
```

FastAPI calls `get_db()`.

A SQLAlchemy session is created.

------------------------------------------------------------------------

## 4. Service validates the request

The service checks:

``` python
if from_date > to_date:
```

If the range is invalid, a `400 Bad Request` response is returned.

------------------------------------------------------------------------

## 5. Repository executes SQL

The repository executes:

``` sql
SELECT
    i.id AS inventory_id,
    i.purchase_dt AS purchase_date,
    i.cost AS cost,
    d.inventory_details AS details
FROM Inventory i
INNER JOIN InventoryDetails d
    ON i.id = d.inventory_id
WHERE i.purchase_dt BETWEEN :from_date AND :to_date
ORDER BY i.purchase_dt;
```

The date values are passed separately as parameters.

------------------------------------------------------------------------

## 6. MySQL returns records

For the example date range:

``` text
2026-01-01 → 2026-06-30
```

MySQL returns:

``` text
Inventory 1
Inventory 2
```

------------------------------------------------------------------------

## 7. Pydantic validates the response

The returned records are validated against:

``` text
InventoryResponse
```

The internal Python names are:

``` text
inventory_id
purchase_date
cost
details
```

The API exposes:

``` text
inventoryId
purchaseDate
cost
details
```

------------------------------------------------------------------------

## 8. FastAPI serializes the response

The final result is converted to JSON and returned to the client.

------------------------------------------------------------------------

# Layer Responsibilities

## Route Layer

Location:

``` text
routes/inventory_routes.py
```

Responsibilities:

-   Define HTTP endpoint
-   Receive query parameters
-   Obtain database session
-   Call service
-   Convert known business exceptions into HTTP errors
-   Define response model

The route should not contain SQL.

------------------------------------------------------------------------

## Service Layer

Location:

``` text
services/inventory_service.py
```

Responsibilities:

-   Business logic
-   Input/business validation
-   Coordinate repository operations

Example:

``` python
if from_date > to_date:
    raise ValueError(...)
```

The service should not directly contain HTTP-specific logic.

------------------------------------------------------------------------

## Repository Layer

Location:

``` text
repositories/inventory_repository.py
```

Responsibilities:

-   Database access
-   SQL queries
-   Execute queries
-   Return database results

The repository should not decide how HTTP errors are represented.

------------------------------------------------------------------------

## Model Layer

Location:

``` text
models/
```

Responsibilities:

-   Represent database tables using SQLAlchemy
-   Define columns
-   Define relationships/foreign keys

------------------------------------------------------------------------

## Schema Layer

Location:

``` text
schemas/inventory_schema.py
```

Responsibilities:

-   Define API response format
-   Validate response data
-   Separate API representation from database representation

------------------------------------------------------------------------

## Database Layer

Location:

``` text
database.py
```

Responsibilities:

-   Load environment configuration
-   Create SQLAlchemy engine
-   Create database sessions
-   Manage session lifecycle

------------------------------------------------------------------------

# Error Handling

The application handles invalid date ranges in the service layer.

Example:

``` python
if from_date > to_date:
    raise ValueError(
        "fromDate cannot be greater than toDate"
    )
```

The route converts this into:

``` http
400 Bad Request
```

with:

``` json
{
  "detail": "fromDate cannot be greater than toDate"
}
```

FastAPI/Pydantic also automatically handles malformed date inputs.

------------------------------------------------------------------------

# Security Considerations

## 1. Credentials are stored in `.env`

Database passwords should not be hardcoded in source code.

------------------------------------------------------------------------

## 2. `.env` is ignored by Git

Make sure `.gitignore` contains:

``` text
.env
```

------------------------------------------------------------------------

## 3. Parameterized SQL

The repository uses:

``` sql
WHERE i.purchase_dt BETWEEN :from_date AND :to_date
```

and passes values separately:

``` python
{
    "from_date": from_date,
    "to_date": to_date
}
```

This is preferable to constructing SQL with string concatenation.

Avoid:

``` python
query = f"SELECT ... WHERE purchase_dt = '{date}'"
```

------------------------------------------------------------------------

## 4. Database sessions are closed

The application uses:

``` python
try:
    yield db
finally:
    db.close()
```

This ensures sessions are released after requests.

------------------------------------------------------------------------

# Design Decisions

## Why FastAPI?

FastAPI provides:

-   Simple REST API development
-   Automatic request validation
-   Automatic JSON serialization
-   Automatic OpenAPI documentation
-   Swagger UI
-   Python type-hint integration

------------------------------------------------------------------------

## Why MySQL?

The problem naturally fits a relational database because:

-   Inventory records are structured
-   Inventory details have a foreign-key relationship
-   SQL JOINs are required
-   Date-based filtering is straightforward
-   Data integrity can be enforced using primary and foreign keys

------------------------------------------------------------------------

## Why SQLAlchemy?

SQLAlchemy provides:

-   Database engine management
-   Connection/session management
-   SQL execution
-   ORM support
-   Database abstraction

The project uses SQLAlchemy for connection/session management while
keeping the main reporting query explicit SQL.

------------------------------------------------------------------------

## Why Repository Pattern?

The Repository isolates database operations from the rest of the
application.

Without a repository:

``` text
Route
 ├── SQL
 ├── validation
 ├── business logic
 └── response
```

With a repository:

``` text
Route
  ↓
Service
  ↓
Repository
  ↓
Database
```

This makes the application easier to test and maintain.

------------------------------------------------------------------------

## Why Service Layer?

The Service layer is responsible for business rules.

For example:

``` text
fromDate must not be after toDate
```

Keeping this outside the route makes the business logic reusable if
another interface later needs the same functionality.

------------------------------------------------------------------------

## Why separate API schemas from database models?

Database models represent the database.

API schemas represent the public API contract.

They do not have to be identical.

For example:

``` text
Database:
inventory_id
purchase_date

API:
inventoryId
purchaseDate
```

This prevents database implementation details from becoming tightly
coupled to the API contract.

------------------------------------------------------------------------

# Future Improvements

The current implementation satisfies the core requirement. For a
production deployment, the following improvements could be added.

## 1. Automated tests

Add a proper test suite using `pytest` and FastAPI's test client.

Possible tests:

-   Successful date-range query
-   Empty result
-   Invalid date range
-   Invalid date format
-   Database failure
-   Repository failure

------------------------------------------------------------------------

## 2. Centralized exception handling

Instead of handling individual exceptions in routes, application-level
exception handlers can be introduced.

------------------------------------------------------------------------

## 3. Configuration validation

Environment variables can be validated at application startup so missing
database configuration is detected immediately.

------------------------------------------------------------------------

## 4. Connection pool configuration

SQLAlchemy connection-pool settings can be tuned for production
workloads.

------------------------------------------------------------------------

## 5. Database migrations

Alembic can be introduced to manage database schema changes.

------------------------------------------------------------------------

## 6. Authentication and authorization

If inventory data is sensitive, authentication and authorization should
be added.

Possible mechanisms include:

-   JWT
-   OAuth2
-   API keys
-   Role-based access control

------------------------------------------------------------------------

## 7. Logging

Structured application logging can be added for:

-   API requests
-   Database errors
-   Validation errors
-   Application failures

Sensitive information such as passwords must never be logged.

------------------------------------------------------------------------

## 8. Pagination

If the inventory table becomes very large, pagination should be
introduced rather than returning an unlimited number of records.

For example:

``` text
GET /api/inventory/details?fromDate=2026-01-01&toDate=2026-12-31&page=1&pageSize=50
```

------------------------------------------------------------------------

## 9. Date/time handling

The current requirement uses `DATE`, which is appropriate for purchase
dates.

If the business later requires exact purchase timestamps, the database
and API should use appropriate datetime types.

------------------------------------------------------------------------

# Troubleshooting

## MySQL connection refused

Check that the MySQL service is running.

On Windows:

``` text
services.msc
```

Look for:

``` text
MySQL80
```

and verify that it is running.

Also verify:

``` text
Host: localhost
Port: 3306
```

------------------------------------------------------------------------

## Database connection fails

Verify `.env`:

``` env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=inventory_db
```

Also verify that the database exists:

``` sql
SHOW DATABASES;
```

------------------------------------------------------------------------

## API returns 500 ResponseValidationError

Check that the repository result fields match the Pydantic schema.

The current internal fields are:

``` text
inventory_id
purchase_date
cost
details
```

The API aliases are:

``` text
inventoryId
purchaseDate
cost
details
```

------------------------------------------------------------------------

## API returns 404

Make sure the server is running:

``` bash
uvicorn main:app --reload
```

and use:

``` text
http://127.0.0.1:8000/docs
```

The endpoint is:

``` text
GET /api/inventory/details
```

------------------------------------------------------------------------

# Summary

This project implements a clean, layered REST API for retrieving
inventory details between two dates.

The main request flow is:

``` text
HTTP Request
     |
     v
FastAPI Route
     |
     v
Inventory Service
     |
     v
Inventory Repository
     |
     v
SQL JOIN
     |
     v
MySQL
     |
     v
InventoryResponse
     |
     v
JSON Response
```

The design separates:

-   HTTP/API handling
-   Business logic
-   Database access
-   Database models
-   API response schemas
-   Configuration

This makes the project easier to understand, test, maintain, and extend.

------------------------------------------------------------------------

## Quick Start

``` bash
# Create and activate virtual environment
python -m venv venv
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure .env
# DB_HOST=localhost
# DB_PORT=3306
# DB_USER=root
# DB_PASSWORD=your_password
# DB_NAME=inventory_db

# Start API
uvicorn main:app --reload
```

Open:

``` text
http://127.0.0.1:8000/docs
```

Then execute:

``` text
GET /api/inventory/details?fromDate=2026-01-01&toDate=2026-06-30
```

Expected status:

``` text
200 OK
```
