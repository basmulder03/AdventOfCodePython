"""
HTTP session setup for talking to the Advent of Code website.
"""
import ssl

import requests
from requests.adapters import HTTPAdapter

# Identifies this tool to Advent of Code through the GitHub repo, to make Eric happy
USER_AGENT = "https://github.com/basmulder03/AdventOfCodePython"


class SystemTrustAdapter(HTTPAdapter):
    """Also trust the certificates in the operating system's certificate store.

    requests only trusts the certifi bundle by default, which fails behind a proxy
    that re-signs traffic with a company certificate. Verification stays enabled.
    """

    def init_poolmanager(self, *args, **kwargs):
        kwargs["ssl_context"] = ssl.create_default_context()
        return super().init_poolmanager(*args, **kwargs)

    def proxy_manager_for(self, *args, **kwargs):
        kwargs["ssl_context"] = ssl.create_default_context()
        return super().proxy_manager_for(*args, **kwargs)


def create_session() -> requests.Session:
    """Create a session that works both directly and behind a company proxy.

    The proxy itself is picked up from the HTTP_PROXY/HTTPS_PROXY environment variables.
    """
    session = requests.Session()
    session.headers.update({"User-Agent": USER_AGENT})
    session.mount("https://", SystemTrustAdapter())
    return session
