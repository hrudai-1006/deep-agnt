def is_retryable(error):
    return getattr(error, "status", None) in (429, 529)
