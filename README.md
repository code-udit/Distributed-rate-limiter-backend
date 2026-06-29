# Distributed Rate Limiter Backend

### 👨‍💻 Developed By

**Udit U Gunagi**

A production-oriented distributed rate limiting system built with FastAPI, PostgreSQL, Redis, Celery, and JWT Authentication.

This project implements multiple rate limiting algorithms, distributed coordination using Redis, analytics tracking, background job processing, and production-ready API architecture.

## Features

### Authentication & Security

* User Registration
* User Login
* JWT Authentication
* Password Hashing
* Protected Endpoints

### API Key Management

* Create API Keys
* List API Keys
* Delete API Keys
* Unique API Key Generation

Example:

```text
rl_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

### Rate Limiting Algorithms

#### Fixed Window

Limits requests within a fixed time window.

Example:

```text
100 requests / minute
```

#### Sliding Window

Uses Redis Sorted Sets to provide more accurate rate limiting.

#### Token Bucket

Supports:

* Token refill
* Burst traffic
* Smooth request handling

### Strategy Pattern

Rate limiting algorithms are implemented using the Strategy Pattern.

Components:

* FixedWindowLimiter
* SlidingWindowLimiter
* TokenBucketLimiter
* RateLimiterFactory

### Redis Lua Scripts

Atomic rate limiting operations using Redis Lua.

Scripts:

* fixed_window.lua
* sliding_window.lua
* token_bucket.lua

Benefits:

* Atomic execution
* No race conditions
* Better distributed performance

### Distributed Rate Limiting

Supports multiple FastAPI instances sharing:

* Same Redis server
* Same counters
* Same rate limits

### Analytics Logging

Tracks:

* Allowed Requests
* Blocked Requests
* Request Latency
* API Key Usage
* Algorithm Usage
* Request Timestamps

### Background Jobs

Implemented using Celery and Redis.

Tasks:

* Cleanup old request logs

### Dashboard Analytics APIs

Provides analytics endpoints:

```http
GET /analytics/overview
GET /analytics/usage
GET /analytics/trends
```

### Production Hardening

* Pagination
* Filtering
* Search
* Validation
* Error Handling
* Global Rate Limit Middleware

---

# Tech Stack

## Backend

* FastAPI
* Python

## Database

* PostgreSQL

## Cache & Rate Limiting

* Redis

## Background Jobs

* Celery

## Authentication

* JWT
* Passlib

## ORM

* SQLAlchemy

## Database Migrations

* Alembic

---

# Project Architecture

```text
Client
   │
   ▼
FastAPI
   │
   ├── Authentication
   ├── API Keys
   ├── Rate Limiting
   ├── Analytics
   │
   ▼
Redis
   │
   ├── Fixed Window
   ├── Sliding Window
   ├── Token Bucket
   └── Lua Scripts
   │
   ▼
PostgreSQL
   │
   ├── Users
   ├── API Keys
   ├── Rate Limit Configs
   └── Request Logs
   │
   ▼
Celery Workers
```

---

# Database Schema

## Users

| Column     | Type      |
| ---------- | --------- |
| id         | Integer   |
| name       | String    |
| email      | String    |
| password   | String    |
| created_at | Timestamp |

## API Keys

| Column     | Type      |
| ---------- | --------- |
| id         | Integer   |
| user_id    | Integer   |
| key        | String    |
| name       | String    |
| status     | String    |
| created_at | Timestamp |

## Rate Limit Configs

| Column     | Type      |
| ---------- | --------- |
| id         | Integer   |
| api_key_id | Integer   |
| algorithm  | String    |
| limit      | Integer   |
| window     | Integer   |
| created_at | Timestamp |

## Request Logs

| Column     | Type      |
| ---------- | --------- |
| id         | Integer   |
| api_key_id | Integer   |
| allowed    | Boolean   |
| algorithm  | String    |
| latency    | Float     |
| timestamp  | Timestamp |

---

# API Endpoints

## Authentication

```http
POST /auth/register
POST /auth/login
```

## API Keys

```http
POST /keys
GET /keys
DELETE /keys/{id}
```

## Rate Limiting

```http
POST /limit/check
POST /limit/sliding-window
POST /limit/token-bucket
POST /limit/factory/{algorithm}
```

## Redis Lua Scripts

```http
POST /limit/lua/fixed-window
POST /limit/lua/sliding-window
POST /limit/lua/token-bucket
```

## Analytics

```http
GET /analytics/overview
GET /analytics/usage
GET /analytics/trends
```

## Utility

```http
GET /
GET /redis/ping
```

---

# Environment Variables

Create a `.env` file:

```env
DATABASE_URL=postgresql://username:password@localhost/rate_limiter_db

REDIS_HOST=localhost
REDIS_PORT=6379
REDIS_URL=redis://localhost:6379/0

SECRET_KEY=your_secret_key

ACCESS_TOKEN_EXPIRE_MINUTES=30
ALGORITHM=HS256
```

---

# Local Setup

## Clone Repository

```bash
git clone https://github.com/code-udit/Distributed-rate-limiter-backend.git

cd Distributed-rate-limiter-backend
```

## Create Virtual Environment

```bash
python -m venv venv
```

## Activate Environment

### Windows

```bash
venv\Scripts\activate
```

### Linux/Mac

```bash
source venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Run Database Migrations

```bash
alembic upgrade head
```

## Start FastAPI

```bash
uvicorn app.main:app --reload
```

## Start Celery Worker

```bash
celery -A app.core.celery_app.celery_app worker --pool=solo --loglevel=info
```

---

# Swagger Documentation

Available at:

```text
http://127.0.0.1:8000/docs
```

---

# Key Concepts Implemented

* Distributed Rate Limiting
* Fixed Window Algorithm
* Sliding Window Algorithm
* Token Bucket Algorithm
* Redis Caching
* Redis Lua Scripting
* JWT Authentication
* Strategy Pattern
* Celery Workers
* Analytics Logging
* API Key Management
* Production Middleware
* FastAPI Best Practices

---

# Future Enhancements

* Docker & Docker Compose
* Kubernetes Deployment
* Scheduled Analytics Aggregation
* Daily Analytics Reports
* Grafana Dashboard
* Prometheus Monitoring
* Multi-Region Rate Limiting

---

# Author

Udit

GitHub:
https://github.com/code-udit
