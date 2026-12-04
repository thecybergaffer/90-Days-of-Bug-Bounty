DAY 06 — HTML FORMS AND USER INPUT
Date: 4 December 2026
Environment: Kali Linux, Chromium, Python 3 local test server and Browser Developer Tools
Target: Local practice application at http://127.0.0.1:8000/register

OBJECTIVE
Understand how HTML forms collect user input, how the browser submits that information to a server, and how to inspect the submitted data using Browser Developer Tools and server-side output.

HTML FORM STRUCTURE
The registration page contained fields for username, email and password, together with a Register button.
Using the Elements panel, I inspected the HTML structure and observed attributes such as type, name and required. I also identified a hidden input named role, initially set to user.
type determines the kind of input control displayed by the browser.
name identifies the field when the form data is submitted.
required asks the browser to require a value before normal form submission.
type="hidden" creates a field that is not displayed as a normal input control.
This helped me understand how the browser represents form fields before sending their values to a server.

RUNNING THE LOCAL REGISTRATION PAGE
My first attempt to open the registration page used a local file address ending in /register. Chromium returned ERR_FILE_NOT_FOUND because it was looking for a file at that location.
I then used a local Python server and accessed the page at:
http://127.0.0.1:8000/register
This showed the difference between opening a local file using file:// and accessing a page served over HTTP.

FORM SUBMISSION
I submitted the registration form and inspected the request in the Network panel.
The form submission appeared as a POST request to /register. The server returned a registration confirmation page.
I also tried opening the route directly. That request used GET and returned 501 Unsupported method ('GET'), because the simple practice server did not support GET for that route at the time.
GET is commonly used to request a resource, while POST is commonly used to submit information for processing. The method an endpoint accepts depends on how it is implemented.

INSPECTING THE SUBMITTED DATA
In the Network panel, I selected the registration request and opened the Payload tab.
The submitted fields included:
username
email
password
role
This showed me the information the browser actually sent to the server. I also observed the corresponding submitted values in the local Python server's terminal output.
The test password appeared in both the captured payload and terminal output. These screenshots should be treated as sensitive evidence, and the password must be redacted before the screenshots are uploaded to a public repository. It should not be reused on a real account.

INSPECTING THE HIDDEN ROLE FIELD
The form contained a hidden field with the original value:
<input type="hidden" name="role" value="user">
During the exercise, I changed the submitted value to admin. The Network payload and terminal output showed that the modified value reached the local server.
This demonstrated that a hidden field is still controlled by the client. Hiding a value in the page does not prevent a user from inspecting or changing it.
The observation confirms that the server received the modified value. It does not prove that administrator privileges were granted or that an admin-only function could be accessed. Those outcomes were not demonstrated in this exercise.
The important lesson is that a real application must determine user roles from trusted server-side account information and enforce permissions on the server. It should not grant privileges based only on a value submitted through a browser form.

INPUT VALIDATION AND SERVER RESPONSES
I submitted the form without providing an email address. The server returned an error indicating that an email was required, and the Network panel showed a 400 Bad Request response.
The HTML required attribute can help prevent an ordinary user from submitting an empty field through the normal browser interface. However, client-side validation is not a security boundary. Requests can be modified or constructed outside the normal form, so the server must validate submitted information independently.

Other responses and errors observed during the practical included:
501 Unsupported method ('GET') when the route was opened using an unsupported method.
ERR_FILE_NOT_FOUND when the browser was pointed to an unavailable local file path.
ERR_EMPTY_RESPONSE during a later request.
The empty response screenshot does not establish its exact cause. It would require further investigation alongside the server output.

PYTHON SERVER AND TROUBLESHOOTING
The local Python server displayed request information in the terminal, including the request method, path, status and submitted fields. This made it possible to compare what appeared in the browser's Network panel with what the server received.
During setup, I also encountered a Python TabError caused by inconsistent use of tabs and spaces. After correcting the indentation, the server ran successfully. A KeyboardInterrupt was also shown when the server process was stopped.
These were part of the practical setup and troubleshooting process.
The terminal output also showed the submitted password in plaintext. A real application should not write raw passwords to logs. Sensitive credentials should be excluded from application logs and handled using appropriate secure password-storage practices.

TOOLS USED
Kali Linux
Chromium
Browser Developer Tools — Elements panel
Browser Developer Tools — Network panel
Python 3 local HTTP server
HTML registration form
Terminal

WHAT I OBSERVED
The practical connected the HTML form displayed in the browser with the HTTP request sent to the server. I could inspect the form structure in Elements, view the submitted values in the Network payload and see the received information in the Python server terminal.
The hidden role field was an important observation. Although it was not displayed as a normal form control, its value could still be changed before submission. The server must not rely on client-controlled values when making security-sensitive decisions.
The missing-email test also showed that the server can reject incomplete submissions. Browser-side validation is useful, but server-side validation remains necessary.
No confirmed privilege-escalation vulnerability was established during this exercise.

EVIDENCE
The screenshots from this practical session are stored in the evidence folder.

Day 06 practical completed.
