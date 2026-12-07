 Day 7 - JavaScript Fundamentals and DOM Manipulation

 Practical Objective

The exercise examined how JavaScript interacts with HTML elements in the browser, with particular attention to DOM manipulation, user-controlled input and the security implications of inserting HTML content into web pages.

 Practical Environment

- Operating system: Kali Linux
- Browser: Chromium
- Testing interface: Browser Developer Tools
- Web technologies: HTML and JavaScript
- Local hosting: Python HTTP server

 DOM Inspection and Manipulation

Browser-side JavaScript was used to inspect and modify elements on a web page.

The practical tests covered:

- Accessing page elements through document.querySelector() and document.querySelectorAll().
- Reading page content through document.body.innerText and document.body.innerHTML.
- Modifying the document title and paragraph content.
- Observing how changes to the DOM affect the browser's displayed page.

The tests demonstrated that JavaScript can modify page content directly in the browser. These changes were temporary and disappeared after refreshing the page, which restored the original content from the local server.

 HTML Interpretation and Text Handling

A comparison was performed between the JavaScript properties innerText and innerHTML.

The test input was:

```html
<strong>CyberG</strong>
```

When processed through innerText, the browser displayed the complete input as ordinary text. When processed through innerHTML, the browser interpreted the HTML element and rendered the text in bold.

This established the distinction between displaying user input as text and interpreting it as HTML markup.

 User Input and XSS Testing

A locally hosted HTML page was used to examine how user-controlled input is processed and displayed.

The initial implementation used innerText to display submitted content. This was subsequently changed to innerHTML to observe the security implications of interpreting input as markup.

The following controlled test payload was used:

```html
<img src=x onerror="alert('Input XSS Test')">
```

The browser interpreted the injected image element. When the image failed to load, the onerror event handler executed and displayed the JavaScript alert.

The same input was not executed when the output mechanism was restored to innerText.

Result: The test demonstrated how unsafe DOM insertion can allow attacker-controlled HTML and JavaScript to execute in a browser.

This was a controlled local demonstration, not a vulnerability discovered on an external application.

 Security Findings and Observations

- JavaScript running in the browser can inspect and modify the DOM.
- DOM modifications do not automatically change the original server-side content.
- innerHTML interprets supplied content as HTML markup.
- Inserting untrusted content through innerHTML can create DOM-based XSS risks.
- innerText treats supplied HTML tags as text rather than interpreting them as markup.
- User input must be handled according to its intended context, with appropriate output encoding or sanitisation where HTML rendering is required.

 Conclusion and Learning Outcome

The exercise provided practical experience with JavaScript, DOM manipulation and browser-side input handling. It also demonstrated how an unsafe HTML insertion method can create an opportunity for JavaScript execution.

The main security lesson is that user-controlled content should not be trusted simply because it is received through an ordinary input field. Developers must ensure that content is handled safely before it is rendered in a browser.

The exercise was completed in an isolated local environment using controlled test input.
