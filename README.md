# Automated Email Sender Utility

<p align="left">
  <img src="https://img.shields.io/badge/Python-0F172A?style=flat-square&logo=python&logoColor=3B82F6" alt="Python" />
  <img src="https://img.shields.io/badge/SMTP_%2F_TLS-0F172A?style=flat-square&color=38BDF8" alt="SMTP TLS" />
  <img src="https://img.shields.io/badge/MIME_Formatting-0F172A?style=flat-square&color=8B5CF6" alt="MIME Formatting" />
  <img src="https://img.shields.io/badge/License-MIT-0F172A?style=flat-square&color=8B5CF6" alt="MIT License" />
</p>

An automated bulk email distribution utility built in Python during my **Python Programming Internship at Vaidsys Technologies (Intern ID: 3461)**, supporting MIME personalization, scheduled dispatch, SMTP/TLS transport, and structured delivery error handling.

---

## Execution Workflow

    [ Recipient List + .env Credentials ]
                     │
                     ▼
        [ email_sender.py + python_utilities.py ]
        • MIME Subject & Body Personalization
        • Scheduled Dispatch Delay
        • Connection & Delivery Exception Handling
                     │
                     │ STARTTLS (Port 587)
                     ▼
          [ Gmail SMTP Server ] ──► Delivery Status Logs

---

## Key Features

- **Dynamic MIME Personalization:** Constructs tailored email subjects and message bodies per recipient using Python's `email.mime` modules.
- **Scheduled Execution:** Supports configurable dispatch delays prior to transmission for controlled batch sending.
- **Secure SMTP/TLS Transport:** Authenticates and transmits messages over TLS encryption on port `587` using environment-isolated credentials (`.env`).
- **Fault-Tolerant Delivery Handling:** Tracks per-recipient dispatch status and catches SMTP authentication, network, and server exceptions cleanly.

---

## Execution Proof

<!-- Paste your existing ![Execution Proof](./assets/...) image line here -->

---

## Tech Stack

| Component | Technologies |
| :--- | :--- |
| **Language** | Python 3.x |
| **Email & Transport** | `smtplib`, `email.mime` (MIMEText / MIMEMultipart), TLS (Port 587) |
| **Scheduling & Config** | Python `time` module, `.env` Environment Variables |

---

## Repository Structure

    Automated-Email-Sender/
    ├── assets/                  # Terminal & delivery execution proof screenshots
    ├── docs/
    │   ├── Utkarsh_Deore_Report.pdf
    │   └── Utkarsh_Manoj_Deore_Certificate.pdf
    ├── email_sender.py          # Core SMTP/TLS dispatch & MIME composition script
    ├── python_utilities.py      # Helper routines for formatting & scheduling
    ├── .env.example             # Environment variable template (SMTP credentials)
    ├── .gitignore               # Git exclusion rules
    └── LICENSE                  # MIT License

---

## Quick Start (Local Setup)

1. **Clone the repository:**
   `git clone https://github.com/UtkarshDeore7/Automated-Email-Sender.git && cd Automated-Email-Sender`
2. **Configure environment variables:**
   Copy `.env.example` to `.env` and add your sender email and Gmail App Password.
3. **Run the email dispatcher:**
   `python email_sender.py`

---

## Documentation & Credentials

- **Project Report:** [Utkarsh_Deore_Report.pdf](./docs/Utkarsh_Deore_Report.pdf)
- **Internship Completion Certificate:** [Utkarsh_Manoj_Deore_Certificate.pdf](./docs/Utkarsh_Manoj_Deore_Certificate.pdf)

---

## License

Released under the [MIT License](./LICENSE).
