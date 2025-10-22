# StopFunction.py
# Stop currently running functions on Lovense toys

import requests
import urllib3

# Disable SSL warnings for local connections
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def SendStopFunction(domainUrl, toy_id):
    """
    Immediately stop all running actions on toys.
    
    Args:
        domainUrl: Base URL for Lovense Remote
        toy_id: Specific toy ID (empty string for all toys)
    """
    url = f"{domainUrl}/command"
    data = {
        "command": "Function",
        "action": "Stop",
        "timeSec": 0,
        "toy": toy_id,
        "apiVer": 1
    }

    try:
        response = requests.post(url, json=data, timeout=5, verify=False)
        if response.status_code == 200:
            result = response.json()
            print(f"✅ SendStopFunction Response: {result}")
            return result
        else:
            print(f"❌ SendStopFunction Failed. Status Code: {response.status_code}")
            return {"success": False, "error": f"HTTP {response.status_code}"}
    except Exception as e:
        print(f"❌ SendStopFunction Exception: {e}")
        return {"success": False, "error": str(e)}
