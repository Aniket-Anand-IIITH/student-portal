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


    def logout(self):
        """End the current authenticated session."""
        self.authenticated = False

    def is_authenticated(self):
        """Return whether a user is currently authenticated."""
        return self.authenticated