DAY 05 — BROWSER DEVELOPER TOOLS: NETWORK PANEL

Date: 3 December 2026
Environment: Kali Linux, Chromium and Browser Developer Tools
Target: https://example.com
Status: Practical and understanding session completed

OBJECTIVE

Understand how the browser communicates with web servers, how to inspect network requests and responses, and how to use the Network panel to investigate web application behaviour.

UNDERSTANDING THE NETWORK PANEL

The Network panel in Browser Developer Tools records the network activity that takes place when a webpage loads and operates.

When a user opens a website, the browser sends requests to the web server. The server processes those requests and returns responses. The browser then uses the returned content to display or update the webpage.

I understood that the browser acts as a client and must communicate with the web server to retrieve the resources required by a website.

The Network panel makes this communication visible, allowing a tester to examine what happens behind the scenes rather than relying only on what appears on the screen.

Evidence: "Day 5 Network Panel Overview" (evidence/day5-01-network-panel-overview.webp)

REQUESTS AND WEB RESOURCES

A webpage does not necessarily load as one single resource. The browser may make several requests to retrieve different components required by the page.

During the practical session, I inspected two requests:

- "example.com" — Document
- "s.js" — Script

The main HTML document contained a reference to the JavaScript file. After receiving and reading the HTML, the browser identified the additional resource and made a separate request to retrieve it.

This helped me understand that resources such as HTML, JavaScript and CSS can be requested separately.

Common resource types include:

- Document: The HTML structure of a webpage.
- Script: JavaScript used to provide functionality and behaviour.
- Stylesheet: CSS responsible for the appearance and layout of a webpage.
- Image: Visual resources displayed on a page.

Evidence: "Day 5 Network Panel Overview" (evidence/day5-01-network-panel-overview.webp) · "HTML Response" (evidence/day5-06-html-response.webp)

REQUEST ANALYSIS

Each row in the Network panel represents a network request. The panel provides useful information for understanding how the browser retrieves resources.

Important fields observed include:

- Name: The name of the requested resource.
- Status: The HTTP status returned for the request.
- Type: The category of resource being requested.
- Size: Information about the amount of data transferred or retrieved.
- Time: The duration of the request.
- Waterfall: A visual representation of the timing and sequence of network activity.

I used the available filters, including Doc and JS, to isolate specific resource types and understand how the browser loaded different components.

Evidence: "Day 5 Network Panel Overview" (evidence/day5-01-network-panel-overview.webp)

HTTP STATUS CODES

The practical exposed me to different response statuses and their meanings.

- 200 OK: The request was successfully handled by the server.
- 304 Not Modified: The server indicates that the browser can reuse its cached copy of the resource.
- 403 Forbidden: The server refuses access to the requested resource.
- 404 Not Found: The requested resource could not be found at the specified URL.

An important lesson was that a successful HTTP response does not automatically mean that a website is secure.

A website can return "200 OK" while still containing security weaknesses. HTTP status codes describe how a request was handled; they do not establish the overall security of an application.

I also learned the distinction between "403 Forbidden" and "404 Not Found". A resource may exist but be restricted, or the requested resource may simply not be available at the specified URL.

Evidence: "Document Request and Headers" (evidence/day5-02-document-request-headers.webp) · "Cache Comparison" (evidence/day5-07-cache-disabled-comparison.webp)

REQUEST AND RESPONSE HEADERS

Headers provide additional information about HTTP communication.

Request headers are sent by the browser to the server, while response headers are returned by the server to the browser.

During the practical, I inspected several headers associated with the "example.com" request.

Examples included:

- ":method: GET"
- ":scheme: https"
- ":authority: example.com"
- "Accept-Language"
- "Accept-Encoding"
- "Cache-Control"
- "If-Modified-Since"

The "Accept-Language" header indicates the browser's language preference. For example, a browser requesting French indicates a preference for French content, if the website supports it.

I also examined response headers, including:

- "Server: cloudflare"
- "Content-Type: text/javascript; charset=utf-8"
- "ETag"
- "Last-Modified"
- "Cf-Cache-Status"

The "Content-Type" header was particularly useful in understanding how the browser identifies the format of returned content.

For example:

- "application/json" indicates that the response body contains JSON data.
- "text/html" indicates that the response body contains HTML content.
- "text/javascript" indicates that the response contains JavaScript.

These headers describe the response content and help the browser interpret it correctly.

Evidence:

- "Document Request Headers" (evidence/day5-02-document-request-headers.webp)
- "Response Headers" (evidence/day5-03-response-headers.webp)
- "Request Headers" (evidence/day5-04-request-headers.webp)

RESPONSE BODY INSPECTION

I opened the Response tab for both the main document and the JavaScript resource.

For "example.com", I inspected the returned HTML structure and observed how it referenced the additional JavaScript resource.

For "s.js", I opened the response body and viewed the JavaScript code returned by the server.

This helped establish the distinction between response headers and the response body.

Headers provide information about the response, while the body contains the actual content returned by the server.

Evidence:

- "JavaScript Response" (evidence/day5-05-javascript-response.webp)
- "HTML Response" (evidence/day5-06-html-response.webp)

BROWSER CACHING

Another important part of the practical involved examining how the browser handles cached resources.

I observed that "s.js" initially returned:

"200 OK (from memory cache)"

This indicated that the browser was using a locally cached copy instead of retrieving the resource again from the network.

I then enabled the Disable cache option in Developer Tools and reloaded the page.

The request returned "200 OK" as a normal network response rather than being served from memory cache.

This helped me understand that browser caching can reduce unnecessary network requests by allowing previously retrieved resources to be reused.

I also observed a "304 Not Modified" response during the exercise. This means the server confirmed that the browser's cached representation could still be used. The server does not need to resend the entire resource in that response.

Evidence: "Day 5 Cache Disabled Comparison" (evidence/day5-07-cache-disabled-comparison.webp)

REQUEST TIMING ANALYSIS

I inspected the Timing tab for the "s.js" request to understand the different stages involved in retrieving a resource.

The recorded timing information included:

- Queued: 459.03 ms
- Started: 460.50 ms
- Waiting for server response: 171.18 ms
- Content download: 4.77 ms
- Total duration: 180.22 ms

The Waiting stage showed how long the browser waited before the response began arriving, while Content Download represented the time spent receiving the response body.

This demonstrated that request timing is not just about the total duration. Examining the individual stages helps identify where delays occur.

Evidence: "Day 5 Request Timing" (evidence/day5-08-request-timing.webp)

SECURITY TESTING PERSPECTIVE

One of the main lessons from this exercise was the importance of investigating what happens behind a webpage.

The information displayed on a website does not always reveal how the application processed a request or what information was exchanged with the server.

As a security tester, I need to inspect the actual requests and responses to understand:

- Which endpoint the browser contacted.
- What parameters and data were sent.
- What response the server returned.
- What headers and content were exchanged.
- Whether the returned behaviour was expected.
- Whether access restrictions were properly enforced.

For example, a request containing a parameter such as "id=105" may identify a particular profile or record. Changing that identifier does not automatically establish a vulnerability. The important security question is whether the server properly checks the user's authorisation before returning the requested information.

This is relevant when investigating potential Broken Access Control and Insecure Direct Object Reference (IDOR) vulnerabilities.

The Network panel does not automatically identify vulnerabilities, but it provides useful evidence for investigating application behaviour and understanding the cause of unexpected results.

TOOLS AND TECHNIQUES

- Kali Linux
- Chromium
- Browser Developer Tools
- Network panel
- Request and response inspection
- Resource filtering
- Response body inspection
- Browser cache comparison
- Request timing analysis

KEY TAKEAWAYS

- The browser communicates with web servers through requests and responses.
- A webpage can require several separate resources to load.
- The Network panel provides visibility into browser-server communication.
- HTTP status codes describe request outcomes but do not guarantee application security.
- Request and response headers provide useful information about HTTP communication.
- The Response tab exposes the actual content returned by the server.
- Browser caching allows previously retrieved resources to be reused.
- Timing information helps explain how long different stages of a request take.
- Inspecting requests and responses is an important part of investigating web application security issues.

EVIDENCE REFERENCE

All screenshots for this practical are stored in:

"02-Burp-Suite/evidence/"

The Day 5 evidence files are:

1. "day5-01-network-panel-overview.webp"
2. "day5-02-document-request-headers.webp"
3. "day5-03-response-headers.webp"
4. "day5-04-request-headers.webp"
5. "day5-05-javascript-response.webp"
6. "day5-06-html-response.webp"
7. "day5-07-cache-disabled-comparison.webp"
8. "day5-08-request-timing.webp"
9. "day5-09-final-network-overview.webp"

SESSION CONCLUSION

This exercise helped me move beyond simply viewing a webpage to understanding the communication taking place behind it.

I now understand that the Network panel is useful for investigating what the browser requests, what the server returns and how the application behaves during that exchange.

The most important lesson for me is that security testing requires investigation. Rather than relying only on what appears on the screen, I need to examine the actual communication, understand what happened and use that information to investigate potential security weaknesses.

No vulnerability was identified during this exercise.

Day 05 completed.