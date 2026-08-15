class Dashboard:
    """Provide basic student dashboard information."""

    def __init__(self):
        self.active = True

    def get_summary(self):
        return {
            "status": "active",
            "message": "Student dashboard ready"
        }