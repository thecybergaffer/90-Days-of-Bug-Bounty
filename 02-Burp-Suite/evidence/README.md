# Day 06 - HTML Forms and User Input

These are reconstructed teaching examples based on the Day 06 practical
documented in this repository. They are not claimed to be the exact original
source files used during the session.

## Files
- `registration.html` - registration form with username, email, password and
  a hidden `role` field.
- `server.py` - local Python HTTP server that serves the form and handles
  registration POST requests.

## Run locally
Keep both files in the same directory and run:

```bash
python3 server.py
```

Open in Chromium:

```text
http://127.0.0.1:8000/register
```

Submit the form and inspect the POST request in Browser Developer Tools >
Network > Payload. The terminal prints the username, email and submitted role,
but never prints the password.

## Learning note
The hidden `role` field is client-controlled. Changing it demonstrates that
hidden form fields are not trustworthy security controls. This example does
not grant administrator access. Real applications must obtain roles from
trusted server-side account records and enforce authorisation on the server.
Server-side validation is also required; browser validation alone is not a
security boundary.

Use only in your local practice environment.
