Feature: Zippopotam.us postcode lookup
  As a 3rd party developer
  I want to retrieve location information by country and postcode
  So that I can validate addresses programmatically

  Background:
    Given the API base URL

  @happy_path
  Scenario Outline: Retrieve postcode details successfully
    When I request postcode "<postcode>" for country "<country_code>"
    Then the response status code should be 200
    And the response should contain place "<place_name>"

    Examples:
      | postcode | country_code | place_name      |
      | 90210    | US           | Beverly Hills   |
      | NP10 8QQ | GB           | Newport         |


  # Note:
  # The Zippopotam.us API does not implement proper 404 or 400 handling.
  # Invalid postcodes or unsupported countries currently return 500 (Internal Server Error)
  # And to get a 500 error taking each test is taking about 31 Seconds
  # Abd I am returning None if the repsonse does not return back in 10 sec.
  # These tests capture that behavior for documentation and monitoring purposes.

  @invalid_country
  Scenario Outline: Requesting postcode for unsupported country
    When I request postcode "<postcode>" for country "<country_code>"
    Then the response status code should be <status>

    Examples:
      | postcode | country_code | status |
      | NP10 8QQ | GBR          | None   |
      | 999999   | USA          | None   |

  @empty_value
  Scenario Outline: Lookup invalid postcodes
    When I request postcode "<postcode>" for country "<country_code>"
    Then the response status code should be <status>

    Examples:
      | postcode | country_code | status |
      | NP10     | empty        | 404    |
      | empty    | US           | 404    |
