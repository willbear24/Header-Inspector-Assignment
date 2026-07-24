import requests

response = requests.get(
    "https://jsonplaceholder.typicode.com/posts/1"
)

# Display Specific Headers
print("=== Response Headers ===")
print(f"Total response headers: {len(response.headers)}")
print(f"\nContent-Type: {response.headers['Content-Type']}")
print(f"Content-Length: {response.headers.get('Content-Length', 'Not specified')}")

# Check whether caching headers are present.
caching_headers = ["Cache-Control", "Expires", "ETag", "Last-Modified", "Age", "Pragma"]
found_caching_headers = {
    header: response.headers.get(header)
    for header in caching_headers
    if response.headers.get(header) is not None
}

print("\n=== Caching Header Check ===")
print(f"Caching headers present: {'Yes' if found_caching_headers else 'No'}")

if found_caching_headers:
    for header, value in found_caching_headers.items():
        print(f"{header}: {value}")

# Check whether rate-limiting headers are present.
rate_limit_headers = [
    "X-RateLimit-Limit",
    "X-RateLimit-Remaining",
    "X-RateLimit-Reset",
    "Retry-After",
    "RateLimit-Limit",
    "RateLimit-Remaining",
    "RateLimit-Reset",
]
found_rate_limit_headers = {
    header: response.headers.get(header)
    for header in rate_limit_headers
    if response.headers.get(header) is not None
}

print("\n=== Rate-Limiting Header Check ===")
print(f"Rate-limiting headers present: {'Yes' if found_rate_limit_headers else 'No'}")

if found_rate_limit_headers:
    for header, value in found_rate_limit_headers.items():
        print(f"{header}: {value}")


# Make a POST request to https://httpbin.org/post with a JSON body and custom headers (X-Student-Name set to your name). Print the response, httpbin.org echoes back everything you sent, so you can verify your headers were received.

response = requests.post("https://httpbin.org/post", json={"body": "This is the practice body for the post.", }, headers={"X-Student-Name": "Will Berendsen"})

print("\n=== Response ===")
print(response.json())
