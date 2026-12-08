# Assignment 3: Designing a RESTful URL Scheme

## 1. Library Management System API

This API manages three main resources:

- Books
- Members
- Loans

All endpoints use the `/api/v1/` version prefix.

## 2. API Endpoint Design

### Books

| Method | URL | Purpose | Status Code |
|---|---|---|---|
| GET | `/api/v1/books` | List all books | 200 OK |
| GET | `/api/v1/books/5` | Retrieve book 5 | 200 OK |
| POST | `/api/v1/books` | Create a new book | 201 Created |
| PATCH | `/api/v1/books/5` | Partially update book 5 | 200 OK |
| DELETE | `/api/v1/books/5` | Delete book 5 | 204 No Content |

### Members

| Method | URL | Purpose | Status Code |
|---|---|---|---|
| GET | `/api/v1/members` | List all members | 200 OK |
| GET | `/api/v1/members/3` | Retrieve member 3 | 200 OK |
| POST | `/api/v1/members` | Create a new member | 201 Created |
| PATCH | `/api/v1/members/3` | Partially update member 3 | 200 OK |
| DELETE | `/api/v1/members/3` | Delete member 3 | 204 No Content |

### Nested Resource: Member Loans

A loan represents a book borrowed by a member.

| Method | URL | Purpose | Status Code |
|---|---|---|---|
| GET | `/api/v1/members/3/loans` | List all loans belonging to member 3 | 200 OK |
| POST | `/api/v1/members/3/loans` | Create a new loan for member 3 | 201 Created |

## 3. Update Method Justification

PATCH is used instead of PUT because it allows partial updates.

For example, a client can update a book's availability without replacing all its other details.

## 4. Correcting Bad URL Schemes

### Example 1

**Bad:** `GET /getBooks`

**Correct:** `GET /api/v1/books`

The corrected URL uses the noun `books` instead of the action word `get`, because GET already indicates retrieval.

### Example 2

**Bad:** `POST /addNewBook`

**Correct:** `POST /api/v1/books`

The corrected URL uses the noun `books` because POST already indicates that a new book is being created.

### Example 3

**Bad:** `POST /removeBook?id=4`

**Correct:** `DELETE /api/v1/books/4`

The DELETE method indicates removal, and the book ID is included directly in the URL to identify the resource.

### Example 4

**Bad:** `GET /book/4/getLoans`

**Correct:** `GET /api/v1/books/4/loans`

The corrected URL uses nouns to identify the book and its loans, without including an action word such as `get`.

## 5. Pagination and Filtering

### Pagination

```text
GET /api/v1/books?page=1&per_page=10
```

This retrieves the first 10 books.

### Filtering

```text
GET /api/v1/loans?status=overdue
```

This retrieves loans whose status is overdue.

**Change Classification: Non-breaking**

Adding optional query parameters is a non-breaking change because existing clients can continue using the original endpoints without modification.

## 6. Reflection: Nested Resources

The URL `/api/v1/members/3/loans` is useful when a client wants to retrieve all loans belonging to a particular member.

The URL `/api/v1/loans/15` is useful when a client already knows the loan ID and wants to retrieve that specific loan.

Both URLs are useful depending on whether the client is searching by member or by loan.