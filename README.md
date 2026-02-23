
# Flask Security Lab – Hashing & Credential Protection
![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-Application-black?logo=flask)
![Security Lab](https://img.shields.io/badge/Security-Lab-red)
![TLS](https://img.shields.io/badge/TLS-Enabled-green)
![PBKDF2](https://img.shields.io/badge/Password-Hashed-orange)
![Build](https://img.shields.io/badge/Status-Stable-brightgreen)
## Overview

This project demonstrates the complete security lifecycle of a web authentication system using Flask. It covers:

* Plaintext password vulnerability
* Network-level credential interception
* Secure password hashing using PBKDF2
* HTTPS implementation for encrypted transmission
* Validation using packet capture analysis

The objective is to understand the difference between **data-at-rest security** and **data-in-transit security**, and to implement layered protection mechanisms.

---

## Project Structure

```
flask-security-lab/
│
├── hash_demo.py        # SHA-256 hashing demonstration
├── app.py              # Insecure Flask login (plaintext)
├── secure_app.py       # Secure Flask login (hashed + HTTPS)
└── README.md
```

---

## 1. Hashing Demonstration

`hash_demo.py` demonstrates SHA-256 hashing using Python’s built-in `hashlib` library.

### Run:

```bash
python hash_demo.py
```

This shows how a plaintext password is converted into a fixed-length cryptographic hash.

---

## 2. Insecure Flask Login (Plaintext Storage)

The initial implementation stores passwords in plaintext:

```python
users = {"admin": "admin123"}
```

### Run:

```bash
python app.py
```

Access:

```
http://127.0.0.1:5000
```

### Vulnerabilities Demonstrated

* Plaintext password storage
* Credentials transmitted over HTTP
* Susceptible to network sniffing attacks

---

## 3. Network Credential Interception

Packet capture was performed using:

### Method 1 – tcpdump

```bash
sudo tcpdump -i <interface> -s 0 -A host <server-ip> and tcp port 5000
```

Captured HTTP POST request:

```
username=admin&password=admin123
```

This confirms credentials are visible in plaintext over HTTP.

---

## 4. Secure Password Storage (PBKDF2)

`secure_app.py` replaces plaintext storage with hashed passwords using Werkzeug.

```python
from werkzeug.security import generate_password_hash, check_password_hash
```

Passwords are stored as:

```
pbkdf2:sha256:600000$<salt>$<derived_key>
```

### Run (HTTP mode):

```bash
python secure_app.py
```

### Security Improvement

* No plaintext password storage
* Automatic salting
* Iterative hashing (PBKDF2)
* Secure password verification

However, credentials are still visible over HTTP.

---

## 5. HTTPS Implementation (Transport Security)

To protect credentials during transmission:

```python
app.run(host="0.0.0.0", port=5000, ssl_context='adhoc')
```

Install required dependency:

```bash
pip install cryptography
```

Access:

```
https://<server-ip>:5000
```

Packet capture now shows encrypted TLS traffic instead of readable credentials.

---

## Security Architecture

| Layer        | Vulnerability               | Mitigation             |
| ------------ | --------------------------- | ---------------------- |
| Storage      | Plaintext password exposure | PBKDF2 hashing         |
| Transmission | HTTP sniffing               | HTTPS (TLS encryption) |
| Verification | Direct comparison           | Secure hash validation |

---

## Key Learnings

* Hashing protects stored passwords, not network transmission.
* HTTP exposes credentials to passive attackers.
* HTTPS encrypts traffic and prevents packet-level credential theft.
* Secure authentication requires layered defense.

---

## Tools Used

* Python
* Flask
* Werkzeug
* tcpdump
* VirtualBox (Bridged Networking)
* TLS (HTTPS)

---

## How to Run Complete Secure Version

```bash
pip install flask werkzeug cryptography
python secure_app.py
```

Then access:

```
https://<server-ip>:5000
```

---

## Final Outcome

This project demonstrates:

* Vulnerability identification
* Exploitation proof
* Secure storage implementation
* Transport-layer encryption
* Validation through packet capture

It reflects practical application of modern authentication security principles and layered defense architecture.

---


