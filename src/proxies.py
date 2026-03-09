"""Proxy hook models for challenge-aware runs."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class ProxyConfig:
    endpoint: str
    username: str | None = None
    password: str | None = None


def build_proxy_dict(config: ProxyConfig | None) -> dict[str, str] | None:
    if config is None:
        return None
    if config.username and config.password:
        scheme, rest = config.endpoint.split("://", 1)
        auth_endpoint = f"{scheme}://{config.username}:{config.password}@{rest}"
    else:
        auth_endpoint = config.endpoint
    return {"http": auth_endpoint, "https": auth_endpoint}
