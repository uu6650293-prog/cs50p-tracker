# Study & Typing Progress Tracker

#### Video Demo: https://youtu.be/YOUR_VIDEO_ID_HERE

#### Description:
Study & Typing Progress Tracker is a command-line Python application developed as my final project for CS50's Introduction to Programming with Python (CS50P). The program helps students track academic scores and typing speed records (words per minute) over time using a simple interactive menu with options to add a score or WPM record, view all saved records, view a summary and target check, or exit. Rather than relying on scattered notes or mental estimates, users can keep an organized log of their practice sessions and immediately see how their recent performance compares against target benchmarks.

Inside project.py, the application separates the interactive main() loop from modular top-level helper functions responsible for validating and saving records, loading existing entries, computing summary statistics, and evaluating progress against targets. Keeping input handling isolated from calculation and storage logic makes the program easier to maintain and allows each helper to be verified independently. Unit tests in test_project.py exercise the non-main functions in project.py using pytest, covering normal entries, edge cases, and invalid inputs, while README.md documents the project overview, architecture, setup, and usage.

#### Repository Structure:
- project.py: Contains main() and the top-level helper functions for managing study and typing records.
- test_project.py: Contains pytest unit tests for the functions in project.py.
- README.md: Provides project documentation, demo link placeholder, and run instructions.

#### Usage:
Run the tracker with `python project.py` and run the unit test suite with `pytest`.
