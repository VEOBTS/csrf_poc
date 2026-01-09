# CSRF Proof of Concept 

## Overview
This project demonstrates:
1. How a CSRF attack works
2. Why browsers allow it
3. How CSRF protection prevents it

Two applications are used:
- A vulnerable bank app (conceptual)
- A secured bank app (implemented)
- A malicious app

---

## What is CSRF?
Cross-Site Request Forgery (CSRF) is an attack where a malicious website
forces a user's browser to send authenticated requests to another site
where the user is already logged in.

The attacker never steals cookies.
The browser sends them automatically.

---

## How the Attack Works
1. User logs into the bank app
2. Browser stores session cookie for the bank
3. User visits a malicious website
4. Malicious site triggers a hidden request to the bank
5. Browser attaches cookies automatically
6. Bank trusts the request

---

## Why Same-Origin Policy Does NOT Stop CSRF
- SOP prevents reading responses
- SOP does NOT prevent sending requests
- CSRF exploits this design

---

## How CSRF Protection Works
The bank generates a random CSRF token:
- Stored in the user's session
- Embedded in legitimate forms

On submission:
- Server validates token
- Requests without a valid token are rejected

Malicious sites cannot:
- Read the token
- Guess the token
- Forge valid requests

---
