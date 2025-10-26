# Insider Test Automation Framework

Selenium-based test automation framework using Python, pytest, and Page Object Model.

## Test Scenario
1. Visit https://useinsider.com/ and check Insider home page is opened or not
2. Select the “Company” menu in the navigation bar, select “Careers” and check Career
page, its Locations, Teams, and Life at Insider blocks are open or not
3. Go to https://useinsider.com/careers/quality-assurance/, click “See all QA jobs”, filter
jobs by Location: “Istanbul, Turkey”, and Department: “Quality Assurance”, check the
presence of the jobs list
4. Check that all jobs’ Position contains “Quality Assurance”, Department contains
“Quality Assurance”, and Location contains “Istanbul, Turkey”
5. Click the “View Role” button and check that this action redirects us to the Lever
Application form page

### Installation
1. Clone the repository
2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running Tests
```bash
python -m pytest tests/test_insider_careers.py
```

## Framework Features
- Page Object Model (POM) pattern
- Explicit waits for reliable element interactions
- Clean separation of test logic and page elements
- Easy to maintain and scale