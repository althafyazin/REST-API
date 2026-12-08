
import requests

url = "https://jsonplaceholder.typicode.com/posts"

# 1. Send the same GET request twice
get_resp1 = requests.get(url, timeout=5)
get_resp2 = requests.get(url, timeout=5)

print("GET REQUEST 1:", get_resp1.status_code)
print("GET REQUEST 2:", get_resp2.status_code)

print("GET RESPONSES IDENTICAL:", get_resp1.json() == get_resp2.json())

# GET is idempotent because repeating the request
# does not change the server's state.


# 2. Send the same POST request twice
payload = {
    "title": "Learning HTTP",
    "body": "Understanding idempotency",
    "userId": 1
}

post_resp1 = requests.post(url, json=payload, timeout=5)
post_resp2 = requests.post(url, json=payload, timeout=5)

print("\nPOST REQUEST 1 ID:", post_resp1.json().get("id"))
print("POST REQUEST 2 ID:", post_resp2.json().get("id"))

# POST is generally not idempotent because repeating
# the same request can create multiple resources.



# JSONPlaceholder is a mock API and does not permanently
# store created resources. Therefore, repeated POST requests
# may return the same ID.
#
# In a real API, repeating a POST request may create
# multiple resources, so POST is generally not idempotent.


# Task 2: Trigger different HTTP status codes

# 200 - OK
resp_200 = requests.get(
    "https://jsonplaceholder.typicode.com/posts/1",
    timeout=5
)
print("\n200 - OK:", resp_200.status_code)


# 201 - Created
resp_201 = requests.post(
    "https://jsonplaceholder.typicode.com/posts",
    json={"title": "Test", "body": "Testing", "userId": 1},
    timeout=5
)
print("201 - Created:", resp_201.status_code)


# 404 - Not Found
resp_404 = requests.get(
    "https://jsonplaceholder.typicode.com/posts/999999",
    timeout=5
)
print("404 - Not Found:", resp_404.status_code)

# 400 - Bad Request
resp_400 = requests.post(
    "https://httpbin.org/status/400",
    timeout=5
)

print("400 - Bad Request:", resp_400.status_code)


def classify_status(code: int) -> str:
    first_digit = str(code)[0]

    if first_digit == "2":
        return "success"
    elif first_digit == "4":
        return "client error"
    elif first_digit == "5":
        return "server error"
    else:
        return "unknown"


# Test the function against all four status codes
print("\nSTATUS CLASSIFICATION")

print("200:", classify_status(resp_200.status_code))
print("201:", classify_status(resp_201.status_code))
print("404:", classify_status(resp_404.status_code))
print("400:", classify_status(resp_400.status_code))



def would_retry(method: str, status_code: int) -> bool:
    method = method.upper()

    if status_code >= 500:
        return method in ("GET", "PUT", "DELETE")

    if status_code == 429:
        return method in ("GET", "PUT", "DELETE")

    return False


print("\nRETRY DECISIONS")

print("GET, 500:", would_retry("GET", 500))
print("POST, 500:", would_retry("POST", 500))
print("DELETE, 503:", would_retry("DELETE", 503))
print("GET, 429:", would_retry("GET", 429))