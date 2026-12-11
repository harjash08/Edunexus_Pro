import os
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "sms.settings")

os.execvp(
    "celery",
    [
        "celery",
        "-A", "sms",
        "worker",
        "--loglevel=info",
        "--pool=solo",
        "--concurrency=1",
    ],
)