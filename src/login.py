class LoginManager:
    """Handle basic student portal login."""

    def __init__(self):
        self.authenticated = False

    def login(self, username, password):
        """Authenticate a user with basic credentials."""
        if username and password:
            self.authenticated = True
            return True

        return False