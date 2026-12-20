def clean_status(status):
    if status not in ["Present", "Absent", "Late"]:
        raise ValueError("Invalid status")
    return status

def attendance_percent(present, total):
    if total == 0:
        return 0
    if present < 0 or present > total:
        raise ValueError("Invalid present count")
    return round((present / total) * 100, 2)

def is_valid_email(email):
    return "@" in email and "." in email
