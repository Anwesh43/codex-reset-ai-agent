from services.base_http_client import BaseHTTPClient
import os 
from dotenv import load_dotenv 
from typing import List, Dict 
load_dotenv()

class CodexResetService:
    def __init__(self):
        self.client = BaseHTTPClient(baseURL=os.environ["CODEX_RESET_BASE_URL"])

    def _handleError(self, e):
        print("Error", str(e))
        return {
            "status": "error",
            "message": str(e)
        }

    def _parseResponse(self, response : Dict, keys : List[str] = []):
        result = {}
        for key in keys:
            if key in response:
                result[key] = response[key]
        return result
    
    def forecast(self):
        try:
            response = self.client.getCall("forecast")
            keys = ["probabilities", "time_window", "context"]
            return self._parseResponse(response = response, keys = keys)
        except Exception as e:
            return self._handleError(e)

    def timeline(self):
        try:
            response = self.client.getCall("timeline")
            keys = ["events", "milestones"]
            return self._parseResponse(response=response, keys = keys)
        except Exception as e:
            return self._handleError(e)

    def statusHistory(self):
        try:
            response = self.client.getCall("status-history")
            keys = ["current", "incidents"]
            return self._parseResponse(response=response, keys = keys)
        except Exception as e:
            return self._handleError(e)

    def feed(self):
        try:
            response = self.client.getCall("feed")
            keys = ["tweets", "profile", "banked_observations"]
            return self._parseResponse(response=response, keys = keys)
        except Exception as e:
            return self._handleError(e)

    def juice(self):
        try:
            response = self.client.getCall("juice")
            keys = ["next_expected_sweep_at", "latest_sweep", "alerts"]
            return self._parseResponse(response = response, keys = keys)
        except Exception as e:
            return self._handleError(e)

    def effortEvidence(self):
        try:
            response = self.client.getCall("effort-evidence")
            keys = ["status", "data"]
            return self._parseResponse(response = response, keys = keys)
        except Exception as e:
            return self._handleError(e)

    def usageReference(self):
        try:
            response = self.client.getCall("usage-reference")
            keys = ["day_count", "cycle_count", "days"]
            return self._parseResponse(response = response, keys = keys)
        except Exception as e:
            return self._handleError(e)

    def pray(self):
        try:
            response = self.client.getCall("pray")
            keys = ["epoch", "wall"]
            return self._parseResponse(response = response, keys = keys)
        except Exception as e:
            return self._handleError(e)
    