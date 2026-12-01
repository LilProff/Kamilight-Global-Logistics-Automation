from fastapi.testclient import TestClient

from app.main import app


def test_privacy_page_is_public_html_meta_can_link_to():
    c = TestClient(app)
    for path in ("/privacy", "/privacy/"):
        r = c.get(path)  # no login: Meta and customers must be able to open it
        assert r.status_code == 200, path
        assert r.headers["content-type"].startswith("text/html")
        body = r.text
        assert "Kamilight Global Logistics" in body
        assert "STOP" in body  # how to opt out
        assert "delete" in body.lower()  # Meta asks for data deletion instructions
        assert "WhatsApp" in body and "AI" in body  # tells people an AI may answer
        assert r.headers["Content-Security-Policy"]  # security headers still applied
