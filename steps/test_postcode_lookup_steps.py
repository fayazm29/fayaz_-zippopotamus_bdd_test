import os
import pytest
from dotenv import load_dotenv
from pytest_bdd import scenarios, given, when, then, parsers

from service_objects.request_handler import RequestHandler

# ---- Load environment ----
load_dotenv()

# ---- Link feature file ----
scenarios('../features/postcode_lookup.feature')


@pytest.fixture
def context():
    """Shared context across steps."""
    return {}


@given("the API base URL")
def set_base_url(context):
    context['base_url'] = os.getenv('BASE_URL')
    assert context['base_url'], "BASE_URL not found in .env"


@when(parsers.cfparse('I request postcode "{postcode}" for country "{country_code}"'))
def request_postcode(context, postcode, country_code):
    handler = RequestHandler(base_url=context['base_url'])
    response = handler.make_request(postcode, country_code)
    context['response'] = response


@then(parsers.cfparse('the response status code should be {expected_status}', extra_types=dict(d=int)))
def verify_status_code(context, expected_status):
    response = context.get('response')

    # Handle case where response timed out or failed
    if response is None:
        actual_status = None
    else:
        actual_status = response.status_code

    # Convert "None" string from feature file to real None
    if isinstance(expected_status, str) and expected_status.lower() == "none":
        expected_status = None
    else:
        try:
            expected_status = int(expected_status)
        except ValueError:
            pass  # leave as string if not integer

    print(f"Expected: {expected_status}, Actual: {actual_status}")
    assert actual_status == expected_status, (
        f"Expected status {expected_status}, got {actual_status}"
    )

@then(parsers.cfparse('the response should contain place "{place_name}"'))
def verify_place_name(context, place_name):
    places = [p['place name'] for p in context['response'].json().get('places', [])]
    assert place_name in places
