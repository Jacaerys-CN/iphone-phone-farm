"""High-level Python client example for the local iOS-OOB-Fleet controller daemon.

Note: Hardware multiplexer firmware and the local OOB vision/scheduler runtime are
distributed as part of the commercial Pro Cluster package.
"""
from __future__ import annotations

import json
import urllib.request
from dataclasses import dataclass
from typing import Any


@dataclass
class FleetClient:
    endpoint: str = "http://127.0.0.1:19740"
    api_token: str = ""

    def _request(self, method: str, path: str, payload: dict[str, Any] | None = None) -> dict[str, Any]:
        url = f"{self.endpoint.rstrip('/')}/{path.lstrip('/')}"
        data = json.dumps(payload).encode("utf-8") if payload is not None else None
        headers = {"Content-Type": "application/json"}
        if self.api_token:
            headers["Authorization"] = f"Bearer {self.api_token}"
        req = urllib.request.Request(url, data=data, headers=headers, method=method)
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read().decode("utf-8"))

    def cluster_health(self) -> dict[str, Any]:
        """Query online iPhones, 5-Ch Mux health, and active worker slots."""
        return self._request("GET", "/v1/cluster/health")

    def submit_batch(
        self,
        workflow: str,
        target_group: str = "default",
        unique_media_lock: bool = True,
        schedule_window_hours: int = 24,
        parallel_workers: int = 10,
    ) -> dict[str, Any]:
        """Submit an unattended multi-device batch job to the OOB-Fleet queue."""
        return self._request(
            "POST",
            "/v1/jobs/submit",
            {
                "workflow": workflow,
                "target_group": target_group,
                "unique_media_lock": unique_media_lock,
                "schedule_window_hours": schedule_window_hours,
                "parallel_workers": parallel_workers,
            },
        )


if __name__ == "__main__":
    print("iOS-OOB-Fleet Client SDK — see README.md for turnkey 20-200+ iPhone deployment.")
