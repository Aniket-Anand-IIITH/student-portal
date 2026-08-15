class Settings:
    """Manage basic student portal settings."""

    def __init__(self):
        self.notifications_enabled = True

    def get_notifications_status(self):
        return self.notifications_enabled

  def enable_notifications(self):
        """Enable student portal notifications."""
        self.notifications_enabled = True

    def disable_notifications(self):
        """Disable student portal notifications."""
        self.notifications_enabled = False