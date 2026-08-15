class Settings:
    """Manage basic student portal settings."""

    def __init__(self):
        self.notifications_enabled = True

    def get_notifications_status(self):
        """Return the notification setting."""
        return self.notifications_enabled

    def enable_notifications(self):
        """Enable student portal notifications."""
        self.notifications_enabled = True

    def disable_notifications(self):
        """Disable student portal notifications."""
        self.notifications_enabled = False


if __name__ == "__main__":
    settings = Settings()

    print(f"Notifications enabled: {settings.get_notifications_status()}")

    settings.disable_notifications()
    print(f"Notifications enabled: {settings.get_notifications_status()}")

    settings.enable_notifications()
    print(f"Notifications enabled: {settings.get_notifications_status()}")