DAY 2 — HTTP METHODS, HEADERS, COOKIES AND SESSIONS

LEARNING OBJECTIVES

Understand how HTTP methods, headers, cookies and sessions work, and how to inspect them using Burp Suite.

HTTP METHODS

GET
- Retrieves information from a server.
- Parameters commonly appear in the URL.
- Testing perspective: Inspect URL parameters and returned data.

POST
- Submits information to a server for processing.
- Data is commonly carried in the request body.
- Testing perspective: Inspect submitted data and how the application processes it.

PUT
- Creates or replaces a resource.
- Testing perspective: Check whether update permissions are properly restricted.

PATCH
- Modifies part of an existing resource.
- Testing perspective: Check which fields can be modified.

DELETE
- Requests the removal of a resource.
- Testing perspective: Verify authorisation before any testing.

HEAD
- Requests response headers without the response body.
- Testing perspective: Inspect resource metadata.

OPTIONS
- Requests information about supported communication methods.
- Testing perspective: Inspect advertised methods and CORS behaviour.

An advertised HTTP method does not automatically mean a user is authorised to perform that action.

HTTP REQUESTS AND RESPONSES

A browser sends an HTTP request to a server. The server processes the request and returns an HTTP response.

Practical observations:

- GET request to https://example.com/
- Response status: 304 Not Modified.
- GET request to https://httpbin.org/forms/post.
- Submitting the form generated a POST request to /post.
- POST content type: application/x-www-form-urlencoded.
- POST response content type: application/json.
- POST response status: 200 OK.

KEY DISTINCTION

GET is commonly used to retrieve information, while POST is commonly used to submit information.

POST does not automatically make submitted information secure. HTTPS protects information in transit.

HTTP HEADERS

Important headers studied:

- Host
- User-Agent
- Accept
- Content-Type
- Content-Length
- Cookie
- Set-Cookie
- Authorization
- Location
- Cache-Control
- Access-Control-Allow-Origin

COOKIES AND SESSIONS

A cookie is information stored by the browser. A session is a mechanism commonly maintained by the server to remember a user's authenticated state.

Typical session process:

- A user logs in.
- The server creates a session.
- The server sends a session identifier using Set-Cookie.
- The browser stores the cookie.
- The browser sends it back using the Cookie request header.
- The server uses the session identifier to recognise the session.

COOKIE SECURITY ATTRIBUTES

Secure
- Restricts cookie transmission to HTTPS connections.

HttpOnly
- Prevents ordinary JavaScript from directly reading the protected cookie.
- Does not prevent malicious JavaScript from executing.

SameSite
- Controls when cookies are sent in cross-site contexts.
- Helps reduce Cross-Site Request Forgery (CSRF) risks.

Path
- Defines the URL paths for which the cookie applies.

Domain
- Defines the domain scope of the cookie.

Important distinctions:

- Secure protects cookie transmission, not JavaScript access.
- HttpOnly restricts direct JavaScript access to the cookie.
- SameSite helps control cross-site cookie transmission.

PRACTICAL EXERCISES

GET AND POST COMPARISON

Target: https://httpbin.org/forms/post

Observations:

- The form page was requested using GET.
- Submitting the form generated a POST request.
- Form data appeared in the POST request body.
- The server returned a JSON response with status 200 OK.

COOKIE STORAGE INSPECTION

Target: https://httpbin.org/cookies

Observations:

- The initial cookie storage table was empty.
- A test cookie was subsequently created.
- Chromium Developer Tools showed the stored cookie.

SET-COOKIE INSPECTION

Test URL:

https://httpbin.org/cookies/set?session_test=cyberg_day2

Burp Suite observations:

- GET request to /cookies/set.
- Server response status: 302.
- The browser followed the redirect to /cookies.
- The subsequent request included a Cookie header.
- The response contained a Set-Cookie header.

Observed cookie attributes:

- Secure
- Path=/

HttpOnly and SameSite were not present in the inspected Set-Cookie header.

The browser successfully stored the test cookie and sent it back in a subsequent request.

TOOLS USED

- Kali Linux
- Burp Suite Community Edition
- Chromium
- Chromium Developer Tools
- httpbin.org

KEY LESSONS

- HTTP methods indicate the intended type of operation.
- Requests and responses contain useful information for security testing.
- Cookies help websites maintain state between requests.
- Set-Cookie is used to set cookies; Cookie is used to send them.
- Cookie attributes provide important security controls.
- Burp Suite allows security testers to inspect HTTP traffic.

COMPLETION STATUS

- [x] GET and POST comparison
- [x] Request and response inspection
- [x] Cookie storage inspection
- [x] Cookie request header inspection
- [x] Set-Cookie response header inspection
- [x] Secure attribute identified
- [x] HttpOnly concept understood
- [x] SameSite concept understood
- [ ] Independent challenge
- [ ] Technical interview assessment
- [ ] GitHub evidence screenshots
