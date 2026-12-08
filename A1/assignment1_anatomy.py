import requests

url="https://jsonplaceholder.typicode.com/posts/1"

response=requests.get(url,timeout=5)
print("HTTP METHOD:",response.request.method)
print("REQUEST URL:",response.request.url)
print("REQUEST HEADERS:",dict(response.request.headers))

print("STATUS CODE:",response.status_code)
print("RESPONSE HEADERS:",response.headers)
print('RESPONSE BODY:',response.json())


post_url = "https://jsonplaceholder.typicode.com/posts"

payload = {
    "title": "My first API request",
    "body": "Learning HTTP and REST",
    "userId": 1
}
#POST using json=
resp_json=requests.post(post_url,json=payload,timeout=5)
print("\nPOST USING JSON=")
print("STATUS CODE:", resp_json.status_code)
print("CONTENT-TYPE:", resp_json.request.headers.get("Content-Type"))


# POST using data=
resp_data = requests.post(post_url, data=payload, timeout=5)

print("\nPOST USING DATA=")
print("STATUS CODE:", resp_data.status_code)
print("CONTENT-TYPE:", resp_data.request.headers.get("Content-Type"))