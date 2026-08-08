"""Simple JSON views for the root routes (fixes 404 on / and /api/)."""

from django.http import JsonResponse


def index(request):
    """Landing route so `GET /` does not return 404."""
    return JsonResponse(
        {
            "service": "AI Resume Builder and Screening System API",
            "message": "Welcome to the AI Resume Builder and Screening System API.",
            "api": "/api/",
            "admin": "/admin/",
        }
    )


def api_index(request):
    """Index of all available API endpoints so `GET /api/` does not return 404."""
    endpoints = [
        {
            "method": "POST",
            "path": "/api/candidate/signup/",
            "description": "Candidate registration (requires verified email OTP).",
        },
        {
            "method": "POST",
            "path": "/api/recruiter/signup/",
            "description": "Recruiter registration (requires verified email OTP).",
        },
        {
            "method": "POST",
            "path": "/api/signup/send-otp/",
            "description": "Send signup OTP to the provided email.",
        },
        {
            "method": "POST",
            "path": "/api/signup/verify-otp/",
            "description": "Verify the signup OTP.",
        },
        {
            "method": "POST",
            "path": "/api/login/",
            "description": "Login with email/username + password, sends a login OTP.",
        },
        {
            "method": "POST",
            "path": "/api/login/verify-otp/",
            "description": "Verify the login OTP and receive JWT tokens.",
        },
        {
            "method": "POST",
            "path": "/api/forgot-password/",
            "description": "Request a password reset link by email.",
        },
        {
            "method": "POST",
            "path": "/api/reset-password/",
            "description": "Reset the password using the emailed token.",
        },
        {
            "method": "POST",
            "path": "/api/resume/upload/",
            "description": "Upload and parse a resume (authenticated).",
        },
    ]
    return JsonResponse(
        {
            "service": "AI Resume Builder and Screening System API",
            "endpoints": endpoints,
        }
    )

