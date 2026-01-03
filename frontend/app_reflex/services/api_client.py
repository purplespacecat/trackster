"""API client for backend communication."""

from config import settings


class APIClient:
    """Client for communicating with the backend API."""

    def __init__(self):
        self.base_url = settings.api_base_url

    # TODO: Extract API methods from State class:
    # - create_note()
    # - get_notes()
    # - delete_note()
    # - generate_summary()
    # - get_latest_summary()
