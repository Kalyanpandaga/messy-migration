## 📦 Project Structure

My project follows a clean layered architecture inspired by Clean Architecture principles:

- **routes/**: Blueprint routes that handle API endpoints and HTTP-specific logic.
- **interactors/**: Business logic handlers. They validate data and interact with storage & presenter layers.
- **storage_interfaces/** & **storage_implementations/**: Define and implement database access methods.
- **presenter_interfaces/** & **presenter_implementations/**: Define and implement response formatting and error handling.
- **dtos/**: Data Transfer Objects used to structure and pass data cleanly between layers.
- **exceptions/**: Custom exception classes for consistent error handling.

---

## ✅ API Changes Summary

### 1. **GET /users**

- Added `offset` and `limit` query parameters to control pagination.
- Default values: `offset=0`, `limit=10`.
- If `limit > 100`, send 400 error response.
- Input validation added for `offset` and `limit`.
- Returns a paginated list of users using a clean presenter layer.

### 2. **GET /user/\<user_id>**

- Validates whether the user with the provided ID exists.
- Returns user details if found, else a structured `User Not Found` error via presenter.

### 3. **POST /users (Create User)**

- Accepts: `name`, `email`, and `password`.
- Validates that all fields are present.
- Validates that the email does not already exist (duplicate check).
- Uses **bcrypt** to hash the password securely before storing in the database.
- Returns success or structured error via presenter.

### 4. **PUT /users/\<user_id> (Update User)**

- Accepts: either `name`, `email`, or both.
- Validates that at least one of them is present.
- If `email` is to be updated, it checks that the new email is not already in use by another user.
- Returns updated success or error messages accordingly.

---

### 🔐 Security Enhancements

- Passwords are hashed using `bcrypt` before storing.
- No raw passwords are stored.
- Duplicate emails are prevented at both create and update time.
- Input sanitization and validation applied throughout.

---

### ⚠️ 400 Error Response Format

All 400 (Bad Request) errors follow a consistent JSON structure via presenter layer:

```json
{
  "status_code": 400,
  "error_code": "SPECIFIC_ERROR_CODE",
  "error_message": "Descriptive message about what went wrong."
}
```

Example:

```json
{
  "status_code": 400,
  "error_code": "DUPLICATE_EMAIL",
  "error_message": "A user with this email already exists."
}
```
