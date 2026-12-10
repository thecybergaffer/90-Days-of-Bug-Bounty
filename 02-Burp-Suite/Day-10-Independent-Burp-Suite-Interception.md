Day 10 - Independent Burp Suite Interception

Practical Objective

The exercise focused on independently intercepting a browser-generated HTTP request using Burp Suite Community Edition, inspecting its basic structure, deciding whether to forward it, and confirming that normal browsing resumes when interception is disabled.

The practical was designed to build confidence in controlling browser traffic through an intercepting proxy.

Practical Environment

- Operating system: Kali Linux
- Virtualisation: Proxmox
- Browser: Chromium
- Interception proxy: Burp Suite Community Edition
- Proxy listener: 127.0.0.1:8080
- Target: https://example.com

Understanding Burp Suite Interception

Burp Suite acts as an intermediary between the browser and the destination web server. Its Proxy Intercept feature can pause requests before they are forwarded, allowing the tester to inspect the traffic.

The main controls examined were:

- Intercept ON: pauses matching requests so they can be inspected.
- Forward: allows the currently paused request to continue to its destination.
- Drop: discards the currently paused request instead of forwarding it.
- Intercept OFF: stops Burp from pausing requests for manual interception, allowing traffic to pass normally.

The distinction between Burp Suite as the proxy and Intercept as a feature within the proxy was clarified.

Practical Exercise - Capturing a Browser Request

Burp Suite was opened in the Kali Linux environment. The proxy listener was available at 127.0.0.1:8080, and Chromium was already configured to route its traffic through Burp.

The Intercept feature was switched ON. Chromium was then used to visit https://example.com.

The browser-generated request appeared in Burp and remained paused before being forwarded. The browser did not finish loading the page until the request was forwarded.

The captured request was inspected in Burp's request panel.

Observed request details:

- HTTP Method: GET
- Requested Path: /
- Host: example.com
- HTTP Version: HTTP/1.1

The request line identified the GET method, the root resource path and the HTTP version. The Host header identified example.com as the destination hostname.

Forwarding the Request

After inspecting the paused request, Forward was selected.

The request was allowed to continue to the destination server. This demonstrated why the browser waited while the request was held by Burp and why forwarding it allowed the page load to proceed.

Restoring Normal Browsing

After forwarding the request, Intercept was switched OFF.

Chromium resumed normal browsing, confirming that Burp was no longer pausing requests for manual inspection.

Key Observations

- Burp successfully intercepted a browser-generated request.
- The request remained paused until it was forwarded.
- The browser did not complete loading the page while the request was held.
- The captured request used GET and requested the root path (/).
- The Host header identified example.com.
- The request displayed HTTP/1.1.
- Switching Intercept OFF allowed normal browsing to resume.

Security Relevance

Request interception is an important part of web application security testing because it allows a tester to examine what a browser sends to a server before the request reaches its destination.

This capability is useful when investigating application behaviour involving:

- User-supplied parameters and form data.
- Authentication requests.
- Session cookies.
- Access-control checks.
- HTTP headers and other request metadata.

The exercise used example.com only to practise basic traffic interception and forwarding. No vulnerability testing or modification of application data was performed.

Conclusion and Learning Outcome

The exercise provided practical experience independently capturing, inspecting and forwarding a browser request using Burp Suite Community Edition.

The main learning outcome was understanding how Burp can pause a request between the browser and server, how Forward allows the request to continue, how Drop would discard a paused request, and how switching Intercept OFF restores normal browsing.

The practical objective was achieved. I successfully identified the HTTP method, requested path, Host header and HTTP version, forwarded the request, and confirmed that Chromium resumed normal browsing after interception was disabled.

