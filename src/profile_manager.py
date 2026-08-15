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

    def update_profile(self, name=None, student_id=None):
        """Update existing profile information."""
        if name:
            self.profile["name"] = name
        if student_id:
            self.profile["student_id"] = student_id

if __name__ == "__main__":
    manager = ProfileManager()
    manager.set_profile("Aniket Anand", "SP001")
    manager.update_profile(student_id="SP002")
    print(manager.get_profile())