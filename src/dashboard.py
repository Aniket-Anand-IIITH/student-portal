class Dashboard:
    """Provide basic student dashboard information."""

    def __init__(self):
        self.active = True

    def get_summary(self):
        return {
            "status": "active",
            "message": "Student dashboard ready"
        }

    def set_status(self, status):
        """Update the dashboard status."""
        self.active = status == "active"

    def is_active(self):
        """Return the current dashboard status."""
        return self.active

if __name__ == "__main__":
    dashboard = Dashboard()
    print(dashboard.get_summary())
    dashboard.set_status("inactive")
    print(f"Dashboard active: {dashboard.is_active()}")

