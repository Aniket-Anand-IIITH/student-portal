class ProfileManager:
    """Manage basic student profile information."""

    def __init__(self):
        self.profile = {}

    def set_profile(self, name, student_id):
        self.profile["name"] = name
        self.profile["student_id"] = student_id

    def get_profile(self):
        """Return the current student profile."""
        return self.profile