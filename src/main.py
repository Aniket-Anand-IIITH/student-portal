def display_welcome_message(student_name):
    """Display a welcome message for a student."""
    print(f"Welcome to Student Portal, {student_name}! [Version B]")


def get_student_name():
    """Collect and validate the student's name."""
    student_name = input("Enter your name: ").strip()

    if not student_name:
        print("Student name cannot be empty.")
        return None

    if len(student_name) < 2:
        print("Student name must contain at least 2 characters.")
        return None

    return student_name


def get_portal_version():
    """Return the current student portal version."""
    return "1.0"


def get_portal_status():
    """Return the current portal status."""
    return "operational"


def main():
    """Run the Student Portal application."""
    student_name = get_student_name()

    if student_name:
        display_welcome_message(student_name)
        print(f"Portal version: {get_portal_version()}")
        print(f"Portal status: {get_portal_status()}")


if __name__ == "__main__":
    main()


# Dashboard integration in progress
dashboard_status = "pending"