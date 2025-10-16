import requests


class RequestHandler:

    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip("/")

    def _sanitize_input(self, value: str) -> str | None:
        """Clean and normalize postcode or country code inputs."""
        if value is None:
            return None
        if isinstance(value, str) and value.lower() == "empty":
            return ""
        if isinstance(value, str):
            return value.strip().split()[0].upper()
            # Fallback for non-string types
        return str(value).strip().split()[0].upper()

    def make_request(self, postcode: str, country_code: str):
        country_code = self._sanitize_input(country_code)
        postcode = self._sanitize_input(postcode)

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
