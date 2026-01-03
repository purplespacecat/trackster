"""Tests for FastAPI endpoints."""

import pytest


class TestNoteEndpoints:
    """Tests for note-related API endpoints."""

    def test_hello_endpoint(self, client):
        """Test the hello endpoint returns correct response."""
        response = client.get("/hello")
        assert response.status_code == 200
        # Add more assertions as needed

    # TODO: Add tests for:
    # - POST /note
    # - GET /notes
    # - DELETE /note/{note_id}


class TestSummaryEndpoints:
    """Tests for AI summary endpoints."""

    # TODO: Add tests for:
    # - POST /notes/summary
    # - GET /notes/summary/latest
    pass
