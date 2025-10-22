# Functions.py
# Send functions to Lovense toys (vibration, rotation, pump, etc.)

import requests
import urllib3

# Disable SSL warnings for local connections
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def GetToys(domainUrl):
    """
    Get list of connected Lovense toys.
    Returns toy information including IDs, names, battery levels.
    """
    url = f"{domainUrl}/command"
    data = {"command": "GetToys"}
    
    try:
        response = requests.post(url, json=data, timeout=5, verify=False)
        if response.status_code == 200:
            result = response.json()
            print(f"✅ GetToys Response: {result}")
            return result
        else:
            print(f"❌ GetToys Failed. Status Code: {response.status_code}")
            return {"success": False, "error": f"HTTP {response.status_code}"}
    except Exception as e:
        print(f"❌ GetToys Exception: {e}")
        return {"success": False, "error": str(e)}

def SendFunction(domainUrl, toy_id, action, duration, loop_running_sec=0, loop_pause_sec=0):
    """
    Send function command to specific Lovense toy.
    
    Args:
        domainUrl: Base URL for Lovense Remote
        toy_id: Specific toy ID (empty string for all toys)
        action: Command like 'Vibrate:10' (0-20), 'Rotate:5' (0-20), 'Pump:2' (0-3)
        duration: Total time in seconds
        loop_running_sec: Time to run in each loop (0 = no loop)
        loop_pause_sec: Time to pause between loops (0 = no loop)
    """
    url = f"{domainUrl}/command"
    data = {
        "command": "Function",
        "action": action,
        "timeSec": duration,
        "toy": toy_id,
        "apiVer": 1
    }
    
    # Add loop parameters if specified
    if loop_running_sec > 0:
        data["loopRunningSec"] = loop_running_sec
        data["loopPauseSec"] = loop_pause_sec

    try:
        response = requests.post(url, json=data, timeout=5, verify=False)
        if response.status_code == 200:
            result = response.json()
            print(f"✅ SendFunction Response: {result}")
            return result
        else:
            print(f"❌ SendFunction Failed. Status Code: {response.status_code}")
            return {"success": False, "error": f"HTTP {response.status_code}"}
    except Exception as e:
        print(f"❌ SendFunction Exception: {e}")
        return {"success": False, "error": str(e)}

def SendPattern(domainUrl, toy_id, pattern, duration):
    """
    Send custom vibration pattern to toy.
    
    Args:
        domainUrl: Base URL for Lovense Remote
        toy_id: Specific toy ID (empty string for all toys)
        pattern: String of intensities (e.g., "5;10;15;20;15;10;5")
                 Each value is intensity (0-20) for 0.1 second
        duration: Total time to run pattern in seconds
    """
    url = f"{domainUrl}/command"
    data = {
        "command": "Pattern",
        "rule": "V:1;F:vrp;S:100#",  # Standard pattern rule format
        "strength": pattern,  # Pattern goes in strength field, not rule
        "timeSec": duration,
        "toy": toy_id,
        "apiVer": 1
    }

    try:
        response = requests.post(url, json=data, timeout=5, verify=False)
        if response.status_code == 200:
            result = response.json()
            print(f"✅ SendPattern Response: {result}")
            return result
        else:
            print(f"❌ SendPattern Failed. Status Code: {response.status_code}")
            return {"success": False, "error": f"HTTP {response.status_code}"}
    except Exception as e:
        print(f"❌ SendPattern Exception: {e}")
        return {"success": False, "error": str(e)}

def SendPreset(domainUrl, toy_id, preset_name, duration):
    """
    Send preset pattern to toy (uses built-in Lovense patterns).
    
    Args:
        domainUrl: Base URL for Lovense Remote
        toy_id: Specific toy ID (empty string for all toys)
        preset_name: Preset name - valid options are:
                     "pulse", "wave", "fireworks", "earthquake"
        duration: Total time to run preset in seconds
    """
    # Validate preset name
    valid_presets = ["pulse", "wave", "fireworks", "earthquake"]
    if preset_name.lower() not in valid_presets:
        print(f"❌ Invalid preset name: {preset_name}")
        print(f"   Valid options: {', '.join(valid_presets)}")
        return {"success": False, "error": f"Invalid preset. Use: {', '.join(valid_presets)}"}
    
    url = f"{domainUrl}/command"
    data = {
        "command": "Preset",
        "name": preset_name.lower(),  # Use string name, not number
        "timeSec": duration,
        "toy": toy_id,
        "apiVer": 1
    }

    try:
        response = requests.post(url, json=data, timeout=5, verify=False)
        if response.status_code == 200:
            result = response.json()
            print(f"✅ SendPreset Response: {result}")
            return result
        else:
            print(f"❌ SendPreset Failed. Status Code: {response.status_code}")
            return {"success": False, "error": f"HTTP {response.status_code}"}
    except Exception as e:
        print(f"❌ SendPreset Exception: {e}")
        return {"success": False, "error": str(e)}
