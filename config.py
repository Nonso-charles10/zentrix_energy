import os

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "zentrix-dev-secret-key-2026")
    COMPANY_NAME = "Zentrix Energy"
    PHONE_PRIMARY = "+234 0706 888 9883"
    EMAIL = "hello@zentrixenergy.ng"
    ADDRESS = "14 Admiralty Way, Lekki Phase 1, Lagos"
