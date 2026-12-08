# CivicSense AI

Run on Windows (Python 3.10+):

    pip install -r requirements.txt
    flask --app app create-staff     (run 3 times: ADMIN, WORKER, COMMISSIONER)
    python app.py                    (open http://127.0.0.1:5000)

Portals: /login, /register (citizen) | /staff/login (admin, worker) | /commissioner/login

Optional email (otherwise status shows NOT_SENT_SMTP_NOT_CONFIGURED):
set SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASS, SMTP_FROM
Other settings: SECRET_KEY, SLA_DAYS (placeholder 7), PRODUCTION=1 (secure cookies)

Not real yet: AI vision model (classification is keyword rules), AI-image/web-copy detection (file hash only), email verification, maps, charts, Postgres/Docker.
