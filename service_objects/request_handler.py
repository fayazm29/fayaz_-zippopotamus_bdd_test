import requests


class RequestHandler:

    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip("/")

    def _sanitize_input(self, value: str, allow_empty: bool = False) -> str:
        """Clean and normalize postcode or country code inputs."""
        if not value or value.lower() == "empty":
            return "" if allow_empty else None
        return value.strip().split()[0].upper()

    def make_request(self, postcode: str, country_code: str):
        country_code = self._sanitize_input(country_code, allow_empty=True)
        postcode = self._sanitize_input(postcode, allow_empty=True)

        url_parts = [self.base_url, country_code, postcode]
        url = "/".join(filter(None, url_parts))  # removes empty strings
        try:
            print(f"Requesting: {url}")
            response = requests.get(url, timeout=10)
            print(f"Response {response.status_code}: {url}")
            return response
        except requests.exceptions.RequestException as e:
            print(f"Request failed: {e}")
            return None
