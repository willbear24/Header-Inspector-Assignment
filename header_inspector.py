import requests

caching_headers = ["Cache-Control", "Expires", "ETag", "Last-Modified", "Age", "Pragma"]
rate_limit_headers = [
    "X-RateLimit-Limit",
    "X-RateLimit-Remaining",
    "X-RateLimit-Reset",
    "Retry-After",
    "RateLimit-Limit",
    "RateLimit-Remaining",
    "RateLimit-Reset",
]


def inspect_headers(url):
    try:
        get_response = requests.get(url, timeout=10)
        get_response.raise_for_status()
    except requests.RequestException as error:
        print(f"\n=== Header inspection: {url} ===")
        print(f"GET request failed: {error}")
        return

    print(f"\n=== Header inspection: {url} ===")
    print(f"Status code: {get_response.status_code}")
    print(f"Total response headers: {len(get_response.headers)}")
    print(f"Content-Type: {get_response.headers.get('Content-Type', 'Not specified')}")
    print(f"Content-Length: {get_response.headers.get('Content-Length', 'Not specified')}")

    found_caching_headers = {
        header: get_response.headers.get(header)
        for header in caching_headers
        if get_response.headers.get(header) is not None
    }
    print("\n=== Caching Header Check ===")
    print(f"Caching headers present: {'Yes' if found_caching_headers else 'No'}")
    for header, value in found_caching_headers.items():
        print(f"{header}: {value}")

    found_rate_limit_headers = {
        header: get_response.headers.get(header)
        for header in rate_limit_headers
        if get_response.headers.get(header) is not None
    }
    print("\n=== Rate-Limiting Header Check ===")
    print(f"Rate-limiting headers present: {'Yes' if found_rate_limit_headers else 'No'}")
    for header, value in found_rate_limit_headers.items():
        print(f"{header}: {value}")


get_urls = [
    "https://jsonplaceholder.typicode.com/posts/1",
    "https://jsonplaceholder.typicode.com/users/1",
    "https://httpbin.org/get",
]
for url in get_urls:
    inspect_headers(url)

student_name = "Will Berendsen"
post_body = {"body": "This is the practice body for the post."}
try:
    post_response = requests.post(
        "https://httpbin.org/post",
        json=post_body,
        headers={"X-Student-Name": student_name},
        timeout=10,
    )
    print("\n=== POST Response ===")
    if post_response.ok:
        try:
            echoed = post_response.json()
        except ValueError as error:
            print(f"POST response was not valid JSON: {error}")
        else:
            if not isinstance(echoed, dict):
                print("POST response JSON did not have the expected format.")
            else:
                echoed_headers = echoed.get("headers", {})
                if not isinstance(echoed_headers, dict):
                    echoed_headers = {}
                echoed_name = echoed_headers.get("X-Student-Name", "MISSING")
                echoed_body = echoed.get("json", "MISSING")
                print(f"X-Student-Name received: {echoed_name}")
                print(f"X-Student-Name matches: {echoed_name == student_name}")
                print(f"Body received: {echoed_body}")
                print(f"Body matches: {echoed_body == post_body}")
    else:
        print(f"POST request failed with status {post_response.status_code}.")
        print(f"Response body: {post_response.text}")
except requests.RequestException as error:
    print(f"POST request failed: {error}")
