import os

MONGO_URI = os.getenv('MONGO_URI', '')
DB_NAME = os.getenv('DB_NAME', 'mystore')
COLLECTION = os.getenv('COLLECTION', 'items')
API_KEY = os.getenv('APP_API_KEY', 'change-me')
OPENROUTER_API_KEY = os.getenv('OPENROUTER_API_KEY', '')
CHAT_MODEL = os.getenv('CHAT_MODEL', 'nvidia/nemotron-3.5-lightning:free')
# Vision model for photo inspections; empty disables the photo path.
# Free OpenRouter vision model; fall back through other free models when the
# upstream provider is rate-limited or down.
VISION_MODEL = os.getenv('VISION_MODEL', 'google/gemma-4-26b-a4b-it:free')
VISION_FALLBACK_MODELS = [model.strip() for model in os.getenv(
    'VISION_FALLBACK_MODELS',
    'particle-ai/particle-1:free,nvidia/nemotron-3.5-super-vl:free,google/gemma-4-31b-it:free'
).split(',') if model.strip()]
CORS_ORIGINS = [value.strip() for value in os.getenv('CORS_ALLOWED_ORIGINS', '*').split(',')]

MESSAGE_CHANNELS = [c.strip() for c in os.getenv('MESSAGE_CHANNELS', 'email').split(',') if c.strip()]
SCHEDULE_TZ = os.getenv('SCHEDULE_TZ', 'America/Chicago')
DAILY_INSPECTION_HOUR = int(os.getenv('DAILY_INSPECTION_HOUR', '3'))
DAILY_INSPECTION_MINUTE = int(os.getenv('DAILY_INSPECTION_MINUTE', '0'))
# Weekly/monthly maintenance reminders: sent only when a workspace has records
# DUE for the frequency (no spam), on their configured day at 03:00 local.
WEEKLY_REMINDER_DAY = os.getenv('WEEKLY_REMINDER_DAY', 'mon')
WEEKLY_REMINDER_HOUR = int(os.getenv('WEEKLY_REMINDER_HOUR', '3'))
MONTHLY_REMINDER_DAY = int(os.getenv('MONTHLY_REMINDER_DAY', '1'))
MONTHLY_REMINDER_HOUR = int(os.getenv('MONTHLY_REMINDER_HOUR', '3'))
AGENTMAIL_API_KEY = os.getenv('AGENTMAIL_API_KEY', '')
AGENTMAIL_BASE_URL = os.getenv('AGENTMAIL_BASE_URL', 'https://api.agentmail.to/v0')
AGENTMAIL_INBOX_ID = os.getenv('AGENTMAIL_INBOX_ID', '')
EMAIL_REPLY_TO = os.getenv('EMAIL_REPLY_TO', '')
ALERT_EMAIL_TO = os.getenv('ALERT_EMAIL_TO', 'efexzium@gmail.com')
