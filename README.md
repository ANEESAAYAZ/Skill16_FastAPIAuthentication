# FastAPI Authentication API

A simple **FastAPI Authentication API** project that demonstrates user authentication, password hashing, JWT token generation and verification, and protected API endpoints.

This project was developed as part of my FastAPI learning journey and demonstrates how authentication can be implemented in a REST API.

## 🚀 Project Overview

This project implements an authentication system using **FastAPI**.

The API includes:

* User login
* Password verification
* Password hashing
* JWT token generation
* JWT token verification
* Current-user authentication
* Protected `My Orders` endpoint
* Database integration

The authentication flow is:

```text
User Login
    ↓
Verify Username & Password
    ↓
Generate JWT Token
    ↓
Send Token to Client
    ↓
Access Protected Endpoint
    ↓
Verify JWT Token
    ↓
Get Current User
    ↓
Return User's Orders
```

## 🛠️ Technologies Used

* **Python**
* **FastAPI**
* **PostgreSQL**
* **SQLAlchemy**
* **Pydantic**
* **JWT**
* **Argon2**
* **Uvicorn**
* **Git & GitHub**
* **VS Code**

## 📁 Project Structure

```text
Skill16_FastAPIAuthentication/
│
├── authentication.py
├── database.py
├── main.py
├── models.py
├── myorders.py
├── schemas.py
├── security.py
├── .gitignore
└── README.md
```

### File Description

| File                | Description                                 |
| ------------------- | ------------------------------------------- |
| `main.py`           | Main FastAPI application                    |
| `authentication.py` | Authentication and login-related routes     |
| `security.py`       | Password hashing and JWT security functions |
| `database.py`       | Database connection and configuration       |
| `models.py`         | SQLAlchemy database models                  |
| `schemas.py`        | Pydantic request and response schemas       |
| `myorders.py`       | Protected My Orders API endpoint            |

## 🔐 Authentication

The project uses **JWT (JSON Web Tokens)** for authentication.

After successful login, the API generates a JWT containing the user's ID.

Example payload:

```json
{
  "user_id": 1
}
```

The token is then verified when accessing protected endpoints.

## 🔑 JWT Authentication Flow

### 1. Login

Send a `POST` request to:

```text
POST /login
```

The server verifies the user's credentials and returns a JWT token.

### 2. Send JWT Token

For protected endpoints, send the token using the Authorization header:

```text
Authorization: Bearer <your-jwt-token>
```

### 3. Access Protected Endpoint

Example:

```text
GET /my_orders
```

The server verifies the JWT token and identifies the current user.

## 📌 API Endpoints

| Method | Endpoint     | Description                           |
| ------ | ------------ | ------------------------------------- |
| `POST` | `/login`     | Authenticate user and generate JWT    |
| `GET`  | `/my_orders` | Get orders for the authenticated user |

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone git@github.com:ANEESAAYAZ/Skill16_FastAPIAuthentication.git
```

### 2. Navigate to the project

```bash
cd Skill16_FastAPIAuthentication
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

#### Windows PowerShell

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

If you have a `requirements.txt` file:

```bash
pip install -r requirements.txt
```

Otherwise, install the required packages used by the project.

## ▶️ Run the Application

Start the FastAPI development server:

```bash
fastapi dev main.py
```

The API will normally be available at:

```text
http://127.0.0.1:8000
```

## 📚 API Documentation

FastAPI automatically provides interactive API documentation.

### Swagger UI

```text
http://127.0.0.1:8000/docs
```

### ReDoc

```text
http://127.0.0.1:8000/redoc
```

You can use Swagger UI to test the authentication and protected endpoints.

## 🧪 Testing Authentication

### Step 1: Login

Use:

```text
POST /login
```

Provide the required login credentials.

### Step 2: Copy the JWT

After successful authentication, copy the JWT returned by the API.

### Step 3: Authorize

In Swagger UI, provide:

```text
Bearer <your-token>
```

### Step 4: Test My Orders

Use:

```text
GET /my_orders
```

The API verifies the JWT before allowing access.

## 🔒 Security Notes

The JWT secret key should **not be hard-coded in a public repository**.

For a production application, store sensitive configuration such as the JWT secret key and database credentials in environment variables or a `.env` file.

Example:

```env
SECRET_KEY=your-secret-key
DATABASE_URL=your-database-url
```

Make sure `.env` is included in `.gitignore`:

```gitignore
.env
.venv/
__pycache__/
*.pyc
```

## 🎯 Learning Objectives

Through this project, I practiced:

* Building REST APIs with FastAPI
* Creating API routers
* Working with PostgreSQL
* Using SQLAlchemy models
* Creating Pydantic schemas
* Password hashing
* Password verification
* JWT token generation
* JWT token verification
* Dependency injection with `Depends()`
* Protecting API endpoints
* Using Swagger UI for API testing
* Managing a Python virtual environment
* Using Git and GitHub

## 🚀 Future Improvements

Possible future enhancements include:

* User registration
* Refresh tokens
* Token expiration
* Role-based authorization
* Admin authentication
* Complete CRUD operations for orders
* Environment-based configuration
* Automated tests
* Docker deployment

## 👩‍💻 Author

**Aneesa Ayaz**

GitHub: [ANEESAAYAZ](https://github.com/ANEESAAYAZ)

## 🧪 Testing with Postman

This project uses **Postman** to test the FastAPI authentication APIs.

### 1. Start the FastAPI server

```bash
fastapi dev main.py
```

The API will run at:

```text
http://127.0.0.1:8000
```

### 2. Login

Create a new request in Postman:

```text
POST http://127.0.0.1:8000/login
```

Select the appropriate request body format required by the API and provide the user's login credentials.

If authentication is successful, the API returns a JWT token.

Example:

```json
{
  "access_token": "your-jwt-token"
}
```

### 3. Copy the JWT Token

Copy the token returned from the login response.

### 4. Access My Orders

Create another request:

```text
GET http://127.0.0.1:8000/my_orders
```

In Postman, open the **Authorization** tab.

Select:

```text
Type: Bearer Token
```

Paste your JWT token into the **Token** field.

Postman will send:

```text
Authorization: Bearer <your-jwt-token>
```

### 5. Send the Request

Click **Send**.

If the token is valid, the protected endpoint will authenticate the user and return the user's orders.

Example response:

```json
{
  "message": "my orders",
  "user_id": 1
}
```

### Authentication Flow

```text
POST /login
      ↓
Verify username & password
      ↓
Generate JWT
      ↓
Copy JWT from response
      ↓
GET /my_orders
      ↓
Authorization: Bearer <JWT>
      ↓
Verify JWT
      ↓
Get current user
      ↓
Return user's orders
```

---

⭐ If you found this project useful, feel free to explore the repository and follow my learning journey in **Python, FastAPI, Data Analytics, Machine Learning, and AI**.
