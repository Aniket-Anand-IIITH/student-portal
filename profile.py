class StudentProfile:
    """Represent a student's basic profile information."""

    def __init__(self, name, student_id, course):
        self.name = name
        self.student_id = student_id
        self.course = course

    def display_profile(self):
        """Display the student's profile."""
        print("\n--- Student Profile ---")
        print(f"Name: {self.name}")
        print(f"Student ID: {self.student_id}")
        print(f"Course: {self.course}")


def create_sample_profile():
    """Create a sample profile for testing."""
    return StudentProfile(
        name="Aniket Anand",
        student_id="SP001",
        course="Bachelor of Physiotherapy"
    )


if __name__ == "__main__":
    profile = create_sample_profile()
    profile.display_profile()