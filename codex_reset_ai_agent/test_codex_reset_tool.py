from tools.codex_reset_tools import timeline, forecast, juice, pray, usageReference, statusHistory, feed, effortEvidence
from typing import Dict 
import json 

def writeFile(fileName : str, data : Dict):
    with open(fileName, "w") as f:
        f.write(json.dumps(data))
    print(f"Data written to {fileName}")

if __name__ == "__main__":
    writeFile("test_timeline.json", timeline())
    writeFile("test_forecast.json", forecast())
    writeFile("test_juice.json", juice())
    writeFile("test_pray.json", pray())
    writeFile("test_usage_reference.json", usageReference())
    writeFile("test_status_history.json", statusHistory())
    writeFile("test_feed.json", feed())
    writeFile("test_effort_evidence.json", effortEvidence())
    