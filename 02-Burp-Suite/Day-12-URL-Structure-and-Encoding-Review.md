 Day 12 - URL Structure and Encoding Review

 Practical Objective

The exercise focused on understanding URL structure, identifying query parameters, and examining how URL encoding represents special characters in web addresses.

The practical also involved using Burp Suite Community Edition to inspect a browser-generated request and its corresponding server response.

The objective was to understand how URLs are structured and how parameters and encoded values appear during HTTP communication.

 Practical Environment

- Operating System: Kali Linux
- Virtualisation: Proxmox
- Browser: Chromium
- Interception Proxy: Burp Suite Community Edition
- Proxy Listener: 127.0.0.1:8080
- Target: https://example.com

 Understanding URL Structure

A URL (Uniform Resource Locator) identifies the location of a resource on the web.

A typical URL can contain several components:

`https://example.com/products/view?id=25&category=books#details`

The components include:

- Scheme: `https`
- Host: `example.com`
- Path: `/products/view`
- Query string: `?id=25&category=books`
- Fragment: `#details`

The path identifies the requested resource, while the query string contains parameters that can provide additional information to the application.

The fragment identifies a section or location within a resource and is generally not included in the HTTP request sent to the server.

 Understanding Query Parameters

Query parameters are values included in the URL, usually after the question mark (`?`).

For example:

`https://example.com/products/view?id=25&category=books`

The parameters are:

- `id=25`
- `category=books`

The ampersand (`&`) separates multiple query parameters.

Other examples include:

- `/search?q=cybersecurity`
- `/login?redirect=/dashboard`
- `/account?user=student`

Applications may use these parameters to determine what information to retrieve or what action to perform.

From a security perspective, parameters are important when examining input validation, access control and application behaviour. However, the presence of a parameter alone does not indicate a vulnerability.

 Understanding URL Encoding and Decoding

URL encoding is used to represent special characters in a format that can be safely included in a URL.

Some common encoded characters include:

- Space: `%20`
- `!`: `%21`
- `#`: `%23`
- `$`: `%24`
- `&`: `%26`
- `+`: `%2B`
- `/`: `%2F`
- `=`: `%3D`
- `?`: `%3F`
- `@`: `%40`

For example:

`John Doe` becomes `John%20Doe`.

The reverse process is called URL decoding, where the encoded representation is converted back into its original character.

URL encoding is not encryption. It does not protect or hide information because encoded values can easily be decoded.

In some form-submission formats, a plus sign (`+`) is also used to represent a space, while `%2B` represents an actual plus sign.

 Practical Exercise - Inspecting URL Parameters in Burp Suite

The following activities were completed:

1. Started the Kali Linux virtual machine in Proxmox.
2. Opened Burp Suite Community Edition.
3. Navigated to Proxy → HTTP history.
4. Visited example.com using Chromium.
5. Inspected the browser-generated request in Burp Suite.
6. Identified the URL path and query parameters.
7. Examined the encoded parameter value in the request.
8. Inspected the corresponding server response.

The request inspected contained:

`GET /?name=John%20Doe&role=student HTTP/2`

The following details were identified:

- HTTP Method: GET
- Requested Path: `/`
- First Parameter: `name=John%20Doe`
- Second Parameter: `role=student`
- Host: example.com
- HTTP Version: HTTP/2

The `%20` in the first parameter represented a space between John and Doe.

The response displayed:

- HTTP Version: HTTP/2
- Status Code: 200
- Status Message: OK
- Content-Type: text/html; charset=utf-8

The response body contained the HTML document returned by the server.

The parameter was visible in the outgoing request, but the response did not visibly display the submitted name or role. Therefore, the practical confirmed how the encoded value was transmitted, not how the server processed or decoded it internally.

 Comparing HTTP Request and Response Versions

An important observation during this exercise was that both the request and response displayed HTTP/2.

This differed from the earlier Day 11 observation, where the request displayed HTTP/1.1 while the response displayed HTTP/2.

This reinforced the importance of checking the actual protocol version shown in each HTTP message rather than assuming they will always be different or identical.

Request headers and response headers also serve different purposes:

- Request headers are sent by the browser to the server.
- Response headers are returned by the server to the browser.

 Security Relevance

Understanding URL structure and encoding is important when investigating web application security.

The concepts covered are relevant to:

- SQL Injection: understanding how application parameters may reach database queries.
- Cross-Site Scripting (XSS): understanding how user input is handled and represented.
- Open Redirects: examining how redirect parameters are processed.
- Path Traversal: understanding how paths and encoded characters are handled.
- Access Control: examining how resource identifiers are supplied through parameters.

These areas will be explored in more detail during later practical sessions.

The target example.com was used strictly for basic URL and HTTP traffic inspection. No vulnerability testing or modification of application data was performed.

 Key Observations

- A URL consists of different components, including the scheme, host, path, query string and fragment.
- The path identifies the requested resource.
- Query parameters provide additional information to an application.
- The ampersand (`&`) separates query parameters.
- `%20` represents a space in URL encoding.
- URL decoding reverses the encoding process.
- URL encoding is not encryption and does not provide confidentiality.
- The request and response both displayed HTTP/2 during this exercise.
- Burp Suite HTTP history provides a useful way to inspect URL parameters in browser-generated requests.

 Conclusion and Learning Outcome

The Day 12 exercise improved my understanding of URL structure and how query parameters are represented during HTTP communication.

I gained practical experience identifying URL components and inspecting encoded parameter values through Burp Suite Community Edition.

I also learned that URL encoding is simply a way of representing special characters and should not be confused with encryption.

The exercise provided a useful foundation for understanding how web applications receive and process user-supplied parameters during security testing.

Day 12 completed.
