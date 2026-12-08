# Assignment 4: Versioning and Breaking Changes

## 1. Classification of API Changes

The following changes are classified as breaking or non-breaking based on their impact on existing clients.

### A. Adding an Optional Publisher Field

**Classification: NON-BREAKING**

Adding an optional `publisher` field does not affect existing clients because they can continue using the existing fields.

### B. Renaming `title` to `book_title`

**Classification: BREAKING**

Renaming `title` to `book_title` breaks existing clients because they can no longer access the response using the old `title` key.

### C. Adding a New Reviews Endpoint

**Classification: NON-BREAKING**

Adding a new reviews endpoint does not affect existing clients because all existing endpoints remain unchanged.

New endpoint:

```text
GET /api/v1/books/<id>/reviews
```

### D. Changing `available` from Boolean to String

**Classification: BREAKING**

Changing `available` from a boolean to a string breaks existing clients because they expect a boolean data type.

Existing response:

```json
{
    "available": true
}
```

Updated response:

```json
{
    "available": "yes"
}
```

## 2. API Versioning and Deprecation Plan

Breaking changes should be introduced in API v2 instead of directly modifying API v1.

Examples:

```text
/api/v1/books/5
/api/v2/books/5
```

Creating `/api/v2/` allows us to introduce breaking changes without disrupting existing clients. The old `/api/v1/` remains available with its original response format while new clients migrate to v2.

### Deprecation Plan

When API v2 is released, API v1 will remain available temporarily for a defined migration period so existing clients can migrate without disruption.

Clients will be informed about the deprecation through official announcements and updated API documentation, including the planned sunset date.

## 3. Design Note: Why Start with API Versioning?

We should start with `/api/v1/` from the beginning because future changes may introduce breaking changes. Versioning allows us to introduce new features or breaking changes through `/api/v2/` without affecting existing clients. Existing clients can continue using v1 while new clients use v2. This makes API maintenance and migration easier.

## 4. Stretch: Deprecation Header

When API v2 is released, the API can return deprecation headers to inform clients that v1 will eventually be discontinued.

Example:

```http
Deprecation: true
Sunset: 2027-06-30
```

- `Deprecation: true` indicates that the API version is deprecated.
- `Sunset` specifies the planned retirement date.

A client receiving these headers should plan to migrate to API v2 before the sunset date to avoid disruption when API v1 is retired.

## 5. Final Reflection

Renaming `title` to `book_title` is as breaking as deleting `title` because existing clients still try to access the `title` key. This can result in a `KeyError`, causing the client application to fail.