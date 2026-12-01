DAY 03 — URL PARAMETER ANALYSIS AND INPUT MANIPULATION

Programme: 90-Day Bug Bounty Learning Programme 
Date: 1 December 2026 
Environment: Kali Linux, Chromium, Burp Suite Community Edition 
Testing Service: HTTPBin 
Status: Completed

OBJECTIVE

Examine how web applications receive and process URL query parameters, how parameter values can be modified during HTTP requests, and the security implications of user-controlled identifiers in relation to access control.

TESTING METHODOLOGY

The exercise used HTTPBin as a controlled testing service. Burp Suite was used to intercept and inspect HTTP requests, identify query parameters, modify selected values and observe the resulting server responses.

REQUEST ANALYSIS

The following GET request was captured using Burp Proxy:

```http
GET /get?name=cyberg&topic=bugbounty HTTP/2
```

The request contained two query parameters:

- `name` — `cyberg`
- `topic` — `bugbounty`

The server returned the submitted values in the JSON response under the `args` object.

PARAMETER MANIPULATION

The captured request was transferred to Burp Repeater. The `name` parameter was changed from `cyberg` to `CyberG`, while the `topic` parameter remained unchanged.

The modified request was submitted, and the response reflected the updated parameter value.

This demonstrated how request parameters can be modified and how an application responds to changes in user-controlled input.

SECURITY ANALYSIS

The exercise introduced the relationship between parameter manipulation and Insecure Direct Object Reference (IDOR).

A scenario involving changes to profile or invoice identifiers was examined to understand how inadequate access control can expose another user's information.

The key distinction established was that parameter manipulation is a testing technique, while IDOR is a vulnerability that occurs when an application fails to enforce appropriate authorisation checks on requested resources.

Changing an identifier alone does not confirm IDOR. Unauthorised access to another user's resource must be established.

TOOLS AND TECHNIQUES

- Burp Proxy — request interception and inspection.
- Burp Repeater — request modification and resubmission.
- Chromium — browser-based interaction.
- HTTPBin — controlled HTTP request and response testing.

OUTCOME

The session provided practical experience in identifying URL query parameters, inspecting GET requests, modifying request values through Burp Repeater and analysing the resulting server responses.

It also strengthened the understanding of parameter manipulation and introduced the importance of server-side authorisation checks when investigating potential IDOR vulnerabilities.

LIMITATIONS

The practical exercise used HTTPBin to demonstrate request manipulation and response behaviour. No vulnerable production application was tested, and no exploitable IDOR vulnerability was discovered. The IDOR discussion was scenario-based.

CONCLUSION

The exercise established a practical foundation for analysing URL parameters and user-controlled input during web application security testing. It also highlighted the importance of verifying access control rather than treating every successful parameter modification as a security vulnerability.

Day 03 completed.
