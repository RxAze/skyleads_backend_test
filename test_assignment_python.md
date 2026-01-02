# Backend Developer (Middle) Test Assignment

## About the Project

SkyLeads is a platform for working with leads. The project utilizes:
To complete the test task, you will need:
- **FastAPI** (Python) / **Fiber** (Golang) / **Spring Boot** (Java) for the backend API (choose one)
- **ClickHouse** for storing and analyzing large amounts of lead data (mock)
- **MinIO** for file storage (CSV exports, cleaned data) (mock)
- **Supabase (PostgreSQL)** for storing user data, transactions, credits (mock)
- **Supabase Auth** for user authentication (mock)

## Assignment

You need to implement a REST API backend with all endpoints required for the frontend application to function. All integrations with external services (ClickHouse, MinIO, Supabase) should be implemented via mocks/stubs. If possible, provide autotests covering at least 60% of scenarios.
If you want, you can run additional local services (e.g., postgresql, clickhouse, etc.), but you may spend extra time on setup. 
Important: please avoid neural networks — we want to see your real backend skills.


### Technical Requirements

1. **Programming Language:** Python, Golang, or Java (your choice)
2. **Framework:** 
   - Python: FastAPI
   - Golang: Gin or Fiber
   - Java: Spring Boot
3. **Authentication:** JWT tokens via Supabase (stub)
4. **Validation:** Pydantic (Python) / struct tags (Golang) / Bean Validation (Java)

---

## Required Endpoints List

### 1. Leads

#### 1.1. `POST /api/v1/leads/query`
**Description:** Query leads from ClickHouse with filters

**Request Body:**
```json
{
  "filters": {
    "states": ["CA", "NY"],
    "city": "Los Angeles",
    "county": "Los Angeles County",
    "zip": "90001",
    "minAge": 25,
    "maxAge": 65,
    "minCreditScore": 600,
    "maxCreditScore": 850
  },
  "limit": 1000,
  "offset": 0,
  "fetchData": true,
  "groupByState": false
}
```

**Response:**
```json
{
  "data": [
    {
      "phone": "+1234567890",
      "first_name": "John",
      "last_name": "Doe",
      "address": "123 Main St",
      "city": "Los Angeles",
      "state": "CA",
      "zip": "90001",
      "county": "Los Angeles County",
      "dob_date": "1980-01-15",
      "email": "john@example.com",
      "row_hash": "abc123..."
    }
  ],
  "total": 50000,
  "limit": 1000,
  "offset": 0,
  "stateCounts": {
    "CA": 25000,
    "NY": 25000
  }
}
```

**ClickHouse Stub:**
- Return mock data based on filters
- Support pagination (limit/offset)
- Return total record count
- Support groupByState for state counts

---

#### 1.2. `POST /api/v1/leads/query/state-counts`
**Description:** Get lead counts by state with filters

**Request Body:**
```json
{
  "filters": {
    "minAge": 25,
    "maxAge": 65
  }
}
```

**Response:**
```json
{
  "stateCounts": {
    "CA": 15000,
    "NY": 12000,
    "TX": 10000
  }
}
```

---

#### 1.3. `POST /api/v1/leads/purchase`
**Description:** Purchase a leads list

**Request Body:**
```json
{
  "list_id": "CUSTOM-1234567890",
  "list_name": "California Leads",
  "records": 5000,
  "price_credits": 150000,
  "is_exclusive": true,
  "lead_phones": ["+1234567890", "+0987654321"],
  "csv_content": "phone,first_name,last_name\n+1234567890,John,Doe"
}
```

**Response:**
```json
{
  "success": true,
  "purchase_id": "uuid-here",
  "new_balance": 850000,
  "message": "Leads purchased successfully"
}
```

**Logic:**
1. Check user's credit balance (Supabase stub)
2. Deduct credits
3. Save CSV to MinIO (stub) and get URL
4. Create a record in the `lead_purchases` table (Supabase stub)
5. Create a transaction in `credit_transactions` (Supabase stub)

**Stubs:**
- **Supabase:** Mock operations with `credits`, `lead_purchases`, `credit_transactions` tables
- **MinIO:** Mock file upload and return mock URL

---

### 2. Credits

#### 2.1. `GET /api/v1/credits/balance`
**Description:** Get user's credits balance

**Response:**
```json
{
  "lead_credits": 1000000,
  "clean_credits": 500000
}
```

**Supabase Stub:**
- Return mock data from `credits` and `profiles` tables

---

#### 2.2. `POST /api/v1/credits/purchase`
**Description:** Create a checkout session for purchasing lead credits

**Request Body:**
```json
{
  "credits": 50000,
  "amount_cents": 150000
}
```

**Response:**
```json
{
  "success": true,
  "checkout_url": "https://checkout.finix.com/...",
  "checkout_id": "checkout-123"
}
```

**Stub:**
- Mock generation of checkout URL (you can use any mock URL)

---

#### 2.3. `POST /api/v1/credits/purchase/clean`
**Description:** Create a checkout session for purchasing clean credits

**Request Body:**
```json
{
  "credits": 100000,
  "amount_cents": 100000
}
```

**Response:**
```json
{
  "success": true,
  "checkout_url": "https://checkout.finix.com/...",
  "checkout_id": "checkout-456"
}
```

---

#### 2.4. `POST /api/v1/credits/transfer`
**Description:** Transfer credits between lead and clean

**Request Body:**
```json
{
  "fromType": "leads",
  "amount": 1000
}
```

**Response:**
```json
{
  "success": true,
  "from_balance": 990000,
  "to_balance": 501000,
  "converted_amount": 1000,
  "message": "Credits transferred successfully"
}
```

**Logic:**
- Lead → Clean: 1 lead = 1 clean
- Clean → Lead: 3 clean = 1 lead (round down)

**Supabase Stub:**
- Mock balance updates in `credits` and `profiles`

---

### 3. Transactions

#### 3.1. `GET /api/v1/transactions`
**Description:** Get user's transaction history

**Query Parameters:**
- `limit` (optional, default: 20)
- `offset` (optional, default: 0)

**Response:**
```json
{
  "transactions": [
    {
      "id": "uuid",
      "type": "purchase",
      "amount": 150.00,
      "credits": 50000,
      "date": "2024-01-15T10:30:00Z",
      "status": "completed",
      "reference": "checkout-123"
    }
  ],
  "total": 50,
  "limit": 20,
  "offset": 0
}
```

**Supabase Stub:**
- Mock data from `credit_transactions` table

---

### 4. Purchased Leads

#### 4.1. `GET /api/v1/purchased-leads`
**Description:** Get the list of purchased leads

**Response:**
```json
{
  "leads": [
    {
      "id": "uuid",
      "package_name": "California Leads",
      "lead_count": 5000,
      "purchase_date": "2024-01-15T10:30:00Z",
      "download_url": "https://minio.example.com/bucket/file.csv"
    }
  ]
}
```

**Supabase Stub:**
- Mock data from `lead_purchases` table

---

#### 4.2. `GET /api/v1/purchased-leads/{purchase_id}/download`
**Description:** Get presigned URL to download a file from MinIO

**Response:**
```json
{
  "success": true,
  "download_url": "https://minio.example.com/bucket/file.csv?presigned-token=...",
  "expires_in": 3600
}
```

**MinIO Stub:**
- Mock generation of presigned URL

---

### 5. Cleaner (Phone Number Cleaning)

#### 5.1. `POST /api/v1/cleaner/process`
**Description:** Start the phone numbers cleaning process

**Request Body:**
```json
{
  "file_name": "phones.csv",
  "total_numbers": 10000,
  "payment_method": "credits",
  "amount_cents": 10000
}
```

**Response:**
```json
{
  "success": true,
  "job_id": "uuid",
  "status": "pending",
  "message": "Job created successfully"
}
```

**Logic:**
1. Create a record in `cleaner_jobs` with status `awaiting_payment` or `pending`
2. If `payment_method: "credits"` - check the balance and deduct credits
3. If `payment_method: "money"` - create a checkout session

**Stubs:**
- **Supabase:** Mock creation of record in `cleaner_jobs`
- **MinIO:** Mock file upload

---

#### 5.2. `GET /api/v1/cleaner/jobs/{job_id}`
**Description:** Get cleaning job status

**Response:**
```json
{
  "id": "uuid",
  "state": "running",
  "total_numbers": 10000,
  "processed_numbers": 5000,
  "wireless_count": 4500,
  "duplicates_count": 300,
  "invalid_count": 200,
  "created_at": "2024-01-15T10:30:00Z"
}
```

**Supabase Stub:**
- Mock data from `cleaner_jobs`
- You may simulate job progress (increase `processed_numbers` for demo)

---

#### 5.3. `GET /api/v1/cleaner/jobs`
**Description:** Get user's cleaning jobs list

**Query Parameters:**
- `status` (optional): `all`, `done`, `running`, `pending`, `failed`
- `limit` (optional, default: 10)
- `offset` (optional, default: 0)

**Response:**
```json
{
  "jobs": [
    {
      "id": "uuid",
      "original_filename": "phones.csv",
      "total_numbers": 10000,
      "wireless_count": 9000,
      "duplicates_count": 500,
      "invalid_count": 500,
      "state": "done",
      "created_at": "2024-01-15T10:30:00Z",
      "amount_cents": 10000
    }
  ],
  "total": 25,
  "limit": 10,
  "offset": 0
}
```

---

#### 5.4. `GET /api/v1/cleaner/jobs/{job_id}/download`
**Description:** Get presigned URL to download the cleaned file

**Response:**
```json
{
  "success": true,
  "download_url": "https://minio.example.com/bucket/clean-file.csv?presigned-token=...",
  "expires_in": 3600
}
```

---

#### 5.5. `POST /api/v1/cleaner/payment`
**Description:** Handle payment for cleaning (for payment_method: "money")

**Request Body:**
```json
{
  "job_id": "uuid",
  "amount_cents": 10000
}
```

**Response:**
```json
{
  "success": true,
  "checkout_url": "https://checkout.finix.com/...",
  "checkout_id": "checkout-789"
}
```

---

### 6. Webhooks

#### 6.1. `POST /api/v1/webhooks/finix`
**Description:** Webhook for handling Finix payment events

**Request Body:**
```json
{
  "event_type": "payment.succeeded",
  "checkout_id": "checkout-123",
  "amount_cents": 150000,
  "metadata": {
    "user_id": "uuid",
    "credits": 50000,
    "type": "lead_credits"
  }
}
```

**Logic:**
1. Check event type
2. Find associated transaction/purchase
3. Update credits balance
4. Update transaction status

**Stub:**
- Mock webhook event processing

---

### 7. Analytics (Optional)

#### 7.1. `GET /api/v1/analytics/filter-logs`
**Description:** Get filter query logs for analytics

**Query Parameters:**
- `days` (optional, default: 7)
- `limit` (optional, default: 100)

**Response:**
```json
{
  "logs": [
    {
      "id": "uuid",
      "filters": {
        "states": ["CA"],
        "minAge": 25
      },
      "result_count": 5000,
      "query_type": "query",
      "created_at": "2024-01-15T10:30:00Z"
    }
  ],
  "total": 150
}
```

**Supabase Stub:**
- Mock data from `filter_query_logs`

---

## Implementation Requirements

### 1. Project Structure
- Follow best practices for the chosen framework
- Separation into layers (routes, services, models, schemas)
- Use dependency injection

### 2. Authentication
- All endpoints (except webhooks) require JWT token
- Extract user_id from JWT token
- Supabase Auth stub: accept any valid JWT format

### 3. Stubs (Mocks)

#### ClickHouse stub:
```python
# Python example
class ClickHouseStub:
    def query(self, sql, filters):
        # Return mock data based on filters
        # Support pagination
        return mock_data
```

#### MinIO stub:
```python
class MinIOStub:
    def upload_file(self, bucket, filename, content):
        # Store in memory or on local file system
        # Return mock URL
        return f"https://minio.example.com/{bucket}/{filename}"
    
    def get_presigned_url(self, bucket, filename):
        # Return mock presigned URL
        return f"https://minio.example.com/{bucket}/{filename}?token=mock"
```

#### Supabase stub:
```python
class SupabaseStub:
    def get_user_credits(self, user_id):
        # Return mock balance
        return {"balance": 1000000}
    
    def create_transaction(self, user_id, data):
        # Store in memory or in local DB (SQLite)
        return {"id": "uuid", ...}
```

### 4. Validation and Error Handling
- Validate all input data
- Correct HTTP status codes
- Clear error messages
- Error logging

### 5. Documentation
- OpenAPI/Swagger docs for all endpoints
- README with launch instructions
- Project structure description

---

## Starred Task ⭐

### Docker + CI/CD + Azure Deploy

Implement a full CI/CD pipeline:

1. **Dockerfile**
   - Multi-stage build (if applicable)
   - Optimized image size
   - Proper dependency handling

2. **CI/CD Pipeline** (GitLab CI or GitHub Actions)
   - **Build:** Build Docker image
   - **Test:** Run unit/integration tests
   - **Push:** Push image to container registry (Docker Hub / Azure Container Registry)
   - **Deploy:** Deploy to Azure Container Instances or Azure App Service

3. **Azure Configuration**
   - Set up Azure Container Registry
   - Configure for Azure Container Instances / App Service
   - Environment variables via Azure Key Vault or App Settings

**Requirements:**
- Pipeline must work (mock credentials can be used)
- Documentation for setting up Azure resources
- `.gitlab-ci.yml` or `.github/workflows/deploy.yml`

---

## Evaluation Criteria

### Main Task (80%)

1. **Completeness** (30%)
   - All endpoints are implemented
   - Correct usage of mocks/stubs
   - All described scenarios are supported

2. **Code Quality** (25%)
   - Adherence to best practices
   - Readability and structure
   - Use of type hints / typing
   - Error handling

3. **Architecture** (15%)
   - Good separation of layers
   - Use of design patterns
   - Solution is scalable

4. **Documentation** (10%)
   - OpenAPI/Swagger
   - Launch instructions (README)
   - Code comments

### Starred Task (20%)

1. **Dockerfile** (5%)
   - Correct build
   - Optimization

2. **CI/CD Pipeline** (10%)
   - Working pipeline
   - All stages implemented

3. **Azure Deploy** (5%)
   - Azure configuration
   - Deployment documentation

---

## What to Submit

1. **Source Code:**
   - Complete project code
   - Well-structured and ready to run

2. **Documentation:**
   - README.md with installation and launch instructions
   - Architecture description
   - Example requests (curl/Postman)

3. **Testing:**
   - How to test all endpoints
   - Example test data

4. **For Starred Task:**
   - Dockerfile
   - CI/CD configuration
   - Azure deployment documentation

---

## Additional Questions

If you have any questions about the assignment, you can ask them. It will not affect your score.

In the end, we care most about code structure, architecture organization, and how you think — not whether the code runs perfectly.
A gentle reminder: please avoid neural networks; we want to see your real skills.
**Good luck!** 🚀