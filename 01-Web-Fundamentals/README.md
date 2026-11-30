
Web Fundamentals

This section documents the foundational concepts and practical exercises completed during the 90-day bug bounty learning programme.

Day 1: Understanding How the Web Works

Date: 30 November 2026  
Status: Completed

1. Learning Objectives

- Understand the client-server model.
- Understand how browsers communicate with web servers.
- Learn the structure and purpose of HTTP requests and responses.
- Identify common HTTP methods, headers and status codes.
- Understand the role of Burp Suite as an intercepting proxy.

2. Key Concepts

Client-Server Model

A browser acts as the client. It sends requests to a web server, which processes those requests and returns responses.

HTTP Requests
An HTTP request is a message sent by a client to a server.
Important request components observed:

- Request method: GET
- Request path: /
- HTTP version
- Host
- User-Agent
- Accept
- Accept-Encoding
- If-Modified-Since

HTTP Responses
An HTTP response is the server's reply to a client request.
Important response components observed:

- HTTP status code
- Server
- ETag
- Last-Modified
- Allow

3. Practical Exercise: Burp Suite and Chromium

Objective: Observe HTTP traffic between a browser and a website.

Tools used:
- Kali Linux
- Burp Suite Community Edition
- Chromium browser

Procedure:

1. Started Burp Suite.
2. Confirmed the proxy listener was running on 127.0.0.1:8080.
3. Launched Chromium using the configured Burp browser launcher.
4. Visited https://example.com.
5. Opened Proxy HTTP history in Burp Suite.
6. Inspected the captured request and corresponding response.


4. Practical Observations

| Item | Observation |
| Browser | Chromium |
| Proxy | Burp Suite |
| Website | example.com |
| Request method | GET |
| Request path | / |
| HTTP version | HTTP/2 |
| Response status | 304 Not Modified |
| Server header | cloudflare |

The browser sent a GET request, and the server returned a 304 Not Modified response.

The 304 response indicates that the resource had not changed since the version represented by the browser's cached copy.

The If-Modified-Since request header was relevant to this conditional request.

5. Understanding Request and Response Headers

Request headers provide information from the client to the server, including browser details, accepted content types and caching conditions.

Response headers provide information from the server to the client, including server information, resource validators and supported methods.

6. Role of Burp Suite

Burp Suite acts as an intermediary proxy between the browser and the website.

It allows an authorised security tester to:

- Observe HTTP requests and responses.
- Inspect headers and parameters.
- Intercept requests.
- Modify requests during authorised testing.


7. Lessons Learned

- The browser acts as the client.
- The server processes client requests and returns responses.
- Requests and responses contain different headers.
- HTTP status codes communicate the outcome of requests.
- A 304 response is not an error.
- Burp Suite helps security testers understand web application communication.


8. Assessment

1. A request header is sent by the client and a response header is sent by the server.
2. A 304 response indicates that the cached resource has not changed.
3. Burp Suite acts as an intermediary proxy that allows traffic to be inspected.

9. Completion Status

- [x] Completed Day 1 reading.
- [x] Watched the recommended introductory video.
- [x] Opened Burp Suite and Chromium.
- [x] Captured HTTP traffic.
- [x] Inspected request and response headers.
- [x] Reviewed the practical findings.

Day 1: Completed

