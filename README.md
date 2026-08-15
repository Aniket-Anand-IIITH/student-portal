\# Student Portal



Student Portal is a Python-based application designed to manage basic student-facing portal functionality.



\## Project Overview



This project is being developed as part of a legacy codebase modernization exercise. The goal is to practice structured Git workflows while gradually improving the application.



\## Current Status



The project currently includes:



\- Python application entry point

\- Student name validation

\- Welcome message functionality

\- Git-based version control



\## Project Structure



\- `src/` - Application source code

\- `docs/` - Project documentation

\- `README.md` - Project documentation

\- `.gitignore` - Files excluded from version control

## Prerequisites

Before running the project, make sure the following are installed:

- Python 3.10 or newer
- Git
- A terminal such as Windows PowerShell
- A GitHub account for repository access

You can verify Python and Git installations with:

```powershell
python --version
git --version

## Setup

Follow these steps to set up the project locally:

1. Clone the repository:

```powershell
git clone https://github.com/Aniket-Anand-IIITH/student-portal.git

2. Enter the project directory:
cd student-portal

3. Verify that Python is available:
python --version

4. Check the repository status:
git status

The project is now ready for development.

## Running the Application

After completing the setup, run the Student Portal application with:

```powershell
python .\src\main.py

The application will ask for the student's name and display a welcome message.

For example:

Enter your name: Aniket
Welcome to Student Portal, Aniket!

## Project Structure Details

The main directories and files serve the following purposes:

- `src/main.py` - Main Python application and entry point.
- `docs/` - Documentation and supporting project material.
- `README.md` - Project overview, setup, and usage documentation.
- `.gitignore` - Prevents temporary, environment, and IDE files from being tracked.

The project structure is intentionally kept simple so that new features can be added through separate Git branches.

## Development Guidelines

When contributing to the project:

1. Create a separate feature branch for new functionality.
2. Make small, focused commits with descriptive messages.
3. Test Python changes before committing them.
4. Review the changes with `git status` and `git diff`.
5. Push the branch to GitHub before creating a merge request or pull request.
6. Keep the `main` branch stable and ready for release.



