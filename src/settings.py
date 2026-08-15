class Settings:
    """Manage basic student portal settings."""

    def __init__(self):
        self.notifications_enabled = True

    def get_notifications_status(self):
        return self.notifications_enabled