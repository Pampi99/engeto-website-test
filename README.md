# Engeto.cz Automated Tests

Automated test suite for engeto.cz website using Playwright and pytest frameworks.

## Project Overview

This project implements three automated tests (with additional functionality tests) using the Playwright framework for Python. The tests target the Engeto.cz website, which offers IT courses and programming education.

**Framework:** Playwright  
**Test Runner:** pytest  
**Language:** Python 3.11+  

## Setup Instructions

### Prerequisites
- Python 3.11 or higher
- pip (Python package manager)

### Installation

1. **Create a virtual environment:**
   ```powershell
   python -m venv .venv
   ```

2. **Activate the virtual environment:**
   - On Windows (PowerShell):
     ```powershell
     .\.venv\Scripts\Activate.ps1
     ```
   - On Windows (Command Prompt):
     ```cmd
     .venv\Scripts\activate.bat
     ```
   - On macOS/Linux:
     ```bash
     source .venv/bin/activate
     ```

3. **Install dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```

4. **Install Playwright browsers:**
   ```powershell
   playwright install
   ```

## Running the Tests

### Run all tests with verbose output:
```powershell
pytest test_engeto.py -v
```

### Run a specific test:
```powershell
pytest test_engeto.py::TestEngetoWebsite::test_homepage_loads_with_correct_title -v
```

### Run tests with additional options:
```powershell
# Run with detailed output and stop on first failure
pytest test_engeto.py -v -x

# Run with extra summary info
pytest test_engeto.py -v --tb=short
```

## Test Cases

The test suite includes 6 comprehensive automated tests:

### 1. Test Homepage Loads with Correct Title
**Test Name:** `test_homepage_loads_with_correct_title`

Verifies that the Engeto homepage loads correctly with the expected page title and displays the main heading.

**Validations:**
- Page title: "Kurzy programování a dalších IT technologií | ENGETO"
- Main heading (h1) is visible

---

### 2. Test Courses Overview Page Loads
**Test Name:** `test_courses_overview_page_loads`

Validates that the courses overview page loads successfully and displays all available courses.

**Validations:**
- URL is correct: `https://engeto.cz/prehled-kurzu/`
- Page contains course cards
- Page has at least one heading

---

### 3. Test Python Akademie Course Page Loads
**Test Name:** `test_python_akademie_course_page_loads`

Ensures that the Python Akademie course page loads with proper course information.

**Validations:**
- URL contains 'python-akademie'
- Main heading contains 'Python'
- Course content is visible

---

### 4. Test Learning Portal Button Navigates
**Test Name:** `test_learning_portal_button_navigates`

Verifies the learning portal button ("Výukový portál") is visible and navigates to the correct URL.

**Validations:**
- Portal links exist on the homepage
- At least one portal link is visible
- Link contains text "Výukový portál"
- Link href points to `https://portal.engeto.com/`

---

### 5. Test Social Media Links Exist
**Test Name:** `test_social_media_links_exist`

Validates that all social media links are present and visible at the bottom of the page.

**Social Platforms Tested:**
- Facebook: https://www.facebook.com/engetocom/
- YouTube: https://www.youtube.com/channel/UCZ5B-ZhfonFTmFH13KUhFNA
- Instagram: https://www.instagram.com/engeto_academy/?hl=cs
- LinkedIn: https://www.linkedin.com/company/engeto/
- Discord: https://discord.gg/MnGxSHVPW9
- Spotify: https://open.spotify.com/show/2OekVhFJDa5hSZvh2kAJAH?si=e3520f47a5b7437f

**Validations:**
- Each social media link exists
- Each link is visible on the page
- Link href matches the expected URL

---

### 6. Test Social Media Links Are Accessible
**Test Name:** `test_social_media_links_are_accessible`

Verifies that all social media links are valid and point to correct platforms.

**Validations:**
- Each social media link is found
- Links are valid HTTPS URLs
- Links point to correct social media platforms

---

## Project Structure

```
projekt3/
├── main.py                 # Main application file (example)
├── test_engeto.py         # Automated test suite with 6 tests
├── requirements.txt       # Project dependencies
├── README.md             # This file
└── .venv/               # Virtual environment (created after setup)
```

## Dependencies

All dependencies are listed in `requirements.txt`:
- **playwright** - Cross-browser automation framework
- **pytest** - Testing framework
- **pytest-playwright** - Pytest plugin for Playwright

Install them with:
```powershell
pip install -r requirements.txt
```

## Test Results Example

```
================================================ test session starts =================================================
platform win32 -- Python 3.11.1, pytest-7.4.3, pluggy-1.6.0
collected 6 items

test_engeto.py::TestEngetoWebsite::test_homepage_loads_with_correct_title PASSED                              [ 16%]
test_engeto.py::TestEngetoWebsite::test_courses_overview_page_loads PASSED                                    [ 33%]
test_engeto.py::TestEngetoWebsite::test_python_akademie_course_page_loads PASSED                              [ 50%]
test_engeto.py::TestEngetoWebsite::test_learning_portal_button_navigates PASSED                               [ 66%]
test_engeto.py::TestEngetoWebsite::test_social_media_links_exist PASSED                                       [ 83%]
test_engeto.py::TestEngetoWebsite::test_social_media_links_are_accessible PASSED                              [100%]

================================================ 6 passed in 11.10s ==================================================
```

## Troubleshooting

### Tests fail with timeout errors
- Increase the wait time or ensure stable internet connection
- Check if the website is accessible

### Playwright browsers not installed
```powershell
playwright install
```

### Virtual environment not activating
Ensure you're running the command from the project root directory where `.venv` folder exists

### Permission denied (on macOS/Linux)
```bash
chmod +x .venv/bin/activate
```

## Notes

- Tests use Chromium browser by default (can be configured in pytest.ini)
- Tests include proper wait states (`networkidle`) for reliable execution
- All tests include descriptive docstrings for documentation
- Each test is independent and can run in any order
