# Task: Fix SMTP 500 errors on OTP email sending + 404 on root/API routes

## Root Cause
`.env` contains placeholder Gmail credentials (`your_email@gmail.com` /
`your_gmail_app_password`), so `smtplib` raises
`SMTPAuthenticationError (535, 5.7.8 Username and Password not accepted)`
in `send_otp_email()` at `ai_resume_building/utils.py:90`, returning 500 for
every OTP flow (`/api/signup/send-otp/`, `/api/login/`, etc.).

## Steps Completed
- [x] Create TODO.md
- [x] Harden email configuration in `root/settings.py` (console-backend fallback)
- [x] Harden `send_otp_email` / `send_reset_password_email` in `ai_resume_building/utils.py`
- [x] Update `ai_resume_building/views.py` to handle email-send failures gracefully
- [x] Add `root/views.py` with `index` + `api_index` views
- [x] Wire routes in `root/urls.py` (fix 404 on `/` and `/api/`)
- [x] Update `.env` comments with App Password guidance
- [x] Run `python manage.py check` — **0 issues**
- [x] Test `/api/` and `/api/signup/send-otp/` — **All pass (200)**
