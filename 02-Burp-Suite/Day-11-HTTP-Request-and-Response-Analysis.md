Day 11 - HTTP Request and Response Analysis

Practical Objective

The exercise focused on understanding how HTTP requests and responses work and how to inspect and interpret them using Burp Suite Community Edition.

The practical involved analysing a browser-generated request, identifying its HTTP method, requested path and headers, and examining the corresponding server response, including its status code, response headers and body.

The objective was to develop a better understanding of browser-to-server communication and how security testers can analyse HTTP traffic during web application testing.

Practical Environment

- Operating System: Kali Linux
- Virtualisation: Proxmox
- Browser: Chromium
- Interception Proxy: Burp Suite Community Edition
- Proxy Listener: 127.0.0.1:8080
- Target: https://example.com

Understanding HTTP Requests and Responses

HTTP (Hypertext Transfer Protocol) is the communication protocol used by clients and web servers to exchange information.

When a user visits a website, the browser sends an HTTP request to the server. The server processes the request and returns an HTTP response.

The basic communication process involves:

- The browser sending an HTTP request.
- The server receiving and processing the request.
- The server returning an HTTP response.
- The browser interpreting the response and displaying the content.

I learned that an HTTP request represents what the client is asking the server to do, while the response represents what the server returns after processing that request.

HTTP Request Analysis

During the practical exercise, I opened Burp Suite and navigated to Proxy → HTTP history.

I selected the GET request associated with example.com and inspected the Request panel.

The following details were identified:

- HTTP Method: GET
- Requested Path: /
- HTTP Version: HTTP/1.1
- Host: example.com
- User-Agent: Mozilla/5.0 (Chromium browser)

The request line contained the HTTP method, requested path and protocol version.

The Host header identified the destination hostname, while the User-Agent header provided information about the browser making the request.

I also observed other request headers, including Accept, Accept-Encoding and browser-related metadata.

This helped reinforce my understanding of how browsers communicate information to web servers through HTTP requests.

HTTP Response Analysis

After examining the request, I inspected the corresponding Response panel in Burp Suite.

The following response details were observed:

- HTTP Version: HTTP/2
- Status Code: 200
- Status Message: OK
- Content-Type: text/html; charset=utf-8
- Server: Cloudflare

The response status indicated that the request was successfully processed.

The Content-Type header identified the returned content as HTML with UTF-8 character encoding.

The response body displayed the HTML document returned by the server.

An important observation was that the request displayed HTTP/1.1, while the response displayed HTTP/2. This demonstrated that the protocol versions shown on the two sides of a proxy connection do not necessarily have to be identical.

Understanding the HTTP Response Body

I inspected the response body and observed the HTML content returned for the requested page.

This helped me understand that the response body contains the content returned for a particular HTTP request.

However, a webpage does not necessarily consist of one single response. The browser may make additional requests to retrieve resources such as:

- CSS files for styling.
- JavaScript files for functionality.
- Images and other media.
- Additional data from application APIs.

Each resource may generate its own HTTP request and response.

This reinforced the understanding that loading a webpage can involve multiple HTTP transactions rather than one request alone.

HTTP Status Codes

The theory session covered the five main HTTP status code categories:

- 1xx - Informational responses.
- 2xx - Successful responses.
- 3xx - Redirection.
- 4xx - Client errors.
- 5xx - Server errors.

Important status codes examined included:

- 200 OK - The request was successfully processed.
- 201 Created - A resource was successfully created.
- 301 Moved Permanently - The resource has been permanently redirected.
- 302 Found - The resource is temporarily redirected.
- 400 Bad Request - The server could not process the request due to a client-side error.
- 401 Unauthorized - Authentication is required or has not been successfully provided.
- 403 Forbidden - The server refuses access to the requested resource.
- 404 Not Found - The requested resource could not be found.
- 500 Internal Server Error - The server encountered an unexpected condition.
- 502 Bad Gateway - A gateway or proxy received an invalid response from an upstream server.
- 503 Service Unavailable - The server is temporarily unable to handle the request.

An important security observation was that a 403 Forbidden response does not conclusively establish whether a resource exists. It only indicates that the server refused the request.

The response alone does not explain the exact reason access was refused.

Request Headers and Response Headers

The exercise also covered the difference between request headers and response headers.

Request headers are sent by the browser to the server and provide information about the request.

Examples include:

- Host
- User-Agent
- Cookie
- Authorization
- Accept

Response headers are returned by the server and provide information about the response.

Examples include:

- Content-Type
- Content-Length
- Set-Cookie
- Location
- Cache-Control

I also learned the distinction between Cookie and Set-Cookie.

The browser generally sends the Cookie header to the server, while the server uses Set-Cookie to instruct the browser to store a cookie.

Cookies and session management will be examined in more detail in a later session.

Practical Exercise - Inspecting HTTP Traffic in Burp Suite

The following activities were completed:

1. Started the Kali Linux virtual machine in Proxmox.
2. Opened Burp Suite Community Edition.
3. Navigated to Proxy → HTTP history.
4. Selected the GET request to example.com.
5. Inspected the Request panel.
6. Identified the HTTP method, requested path, Host header and User-Agent.
7. Inspected the corresponding Response panel.
8. Identified the HTTP status code, Content-Type and response body.
9. Compared the HTTP versions displayed in the request and response.

The exercise was completed successfully, and the request and corresponding response were inspected.

Security Relevance

Understanding HTTP requests and responses is essential when investigating web application security.

The exercise demonstrated how a security tester can inspect the information sent by a browser and examine how the server responds.

This knowledge will be useful when investigating:

- Authentication requests.
- Session cookies.
- User-supplied parameters.
- Access-control mechanisms.
- API communication.
- Response behaviour and server errors.
- Information exposed through HTTP headers and response bodies.

The exercise also reinforced the importance of understanding normal application behaviour before attempting to identify security weaknesses.

The target example.com was used strictly for basic traffic inspection. No vulnerability testing or modification of application data was performed.

Key Observations

- HTTP requests and responses form the basis of browser-to-server communication.
- The GET method was used to request the root resource of example.com.
- The Host header identified the destination hostname.
- The server returned a 200 OK response.
- The Content-Type header identified the response as HTML.
- The response body contained the HTML document returned for the request.
- A webpage may generate multiple HTTP requests to retrieve different resources.
- Request and response protocol versions do not necessarily have to be identical.
- A 403 Forbidden response does not conclusively prove that a resource exists.
- Burp Suite provides a useful interface for examining HTTP communication.

Conclusion and Learning Outcome

The Day 11 exercise strengthened my understanding of HTTP request and response analysis.

I gained practical experience using Burp Suite HTTP history to inspect a browser-generated request and its corresponding server response.

The session reinforced my understanding of HTTP methods, request headers, response headers, status codes and response bodies.

Most importantly, I learned to examine the actual communication between a browser and a server rather than relying only on what appears on a webpage.

This provides an important foundation for future web application security testing.

Day 11 completed.
