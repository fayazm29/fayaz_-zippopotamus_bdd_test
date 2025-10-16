# Zippopotam.us API Test Suite (pytest-bdd)

## Overview
This repository contains a **Behavior-Driven Development (BDD)** test suite built using **pytest-bdd** to validate the [Zippopotam.us](https://api.zippopotam.us) REST API.

The tests cover:
- Valid postcode lookups for supported countries.
- Invalid postcode and unsupported country scenarios.
- Timeout and error handling for non-standard API behavior.

The framework is modular, lightweight, and ready for integration with CI pipelines such as GitHub Actions or Bitbucket Pipelines.

---

## Project Structure

```
zippopotamus_bdd_test/
├── features/
│   └── postcode_lookup.feature
├── steps/
│   └── test_postcode_lookup_steps.py
├── service_objects/
│   └── request_handler.py
├── .env.example
├── requirements.txt
└── pytest.ini
```
---


## Setup Instructions

1. **Clone the repository**
   ```
   git clone https://github.com/fayazm29/fayaz_-zippopotamus_bdd_test.git
   cd zippopotamus_bdd_test
   ```

2. **Create a virtual environment (recommended)**
   
    ```
    python -m venv venv
    source venv/bin/activate  # macOS/Linux
    venv\Scripts\activate     # Windows
    ```

3. **Install dependencies**

    ```
    pip install -r requirements.txt
    ```

4.	**Setup environment variables**

	•   Copy the example file and rename it to .env:

        BASE_URL="https://api.zippopotam.us"


5. **Run Tests Locally**
    ```
    pytest
    ```

**Tech Stack**


	•	Language: Python 3.11+
	•	Framework: pytest-bdd
	•	HTTP Client: requests
	•	Env Management: python-dotenv

