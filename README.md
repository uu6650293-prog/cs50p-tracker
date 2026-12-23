# Study & Typing Progress Tracker

#### Video Demo: https://youtu.be/YOUR_VIDEO_ID_HERE

#### Description:
Study & Typing Progress Tracker is a command-line Python application created as my final project for CS50's Introduction to Programming with Python (CS50P). It lets users log study scores and typing speed records (WPM), view all saved entries, and check a summary against target benchmarks through an interactive menu with options to add records, view all records, view a summary and target check, or exit.

The codebase separates the interactive entry point in project.py from reusable helper functions so persistence, calculations, and formatting can be verified directly with pytest. Unit tests in test_project.py cover the non-main functions in project.py, while README.md documents how the project is structured, installed, run, and tested.

#### Repository Structure:
- project.py: Implements main() and the core helper functions for recording, loading, summarizing, and checking targets.
- test_project.py: Contains pytest unit tests for the functions in project.py.
- README.md: Explains the project's purpose, architecture, setup, and usage.

#### Installation & Usage:
Install pytest if it is not already installed:

pip install pytest

Run the tracker:

python project.py

Run the unit tests:

pytest
