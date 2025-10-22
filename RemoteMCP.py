# RemoteMCP.py
from mcp.server.fastmcp import FastMCP
import sys
import logging
import Functions
import os
import re
import StopFunction

logger = logging.getLogger('RemoteMCP')

# Fix UTF-8 encoding for Windows console
if sys.platform == 'win32':
    sys.stderr.reconfigure(encoding='utf-8')
    sys.stdout.reconfigure(encoding='utf-8')

# Create an MCP server
mcp = FastMCP("RemoteMCP")

domainUrl = ""

# ------------------------
# Utility Functions
# ------------------------

def ConvertIpToDomain(game_mode_ip, https_port) -> tuple:
    """
    Convert a local IP address to the Lovense Remote domain format.

    Args:
        game_mode_ip (str): Local IP address like '192.168.1.1'
        https_port (int): HTTPS port, usually 30010

    Returns:
        tuple: (Formatted domain URL, Status message)
    """
    if not game_mode_ip:
        return None, "❌ IP address cannot be empty"

    ip = game_mode_ip.strip()

    if not re.match(r"^(\d{1,3}\.){3}\d{1,3}$", ip):
        return None, "❌ Invalid IP format (e.g. 192.168.1.1)"

    for part in ip.split('.'):
        try:
            if not 0 <= int(part) <= 255:
                raise ValueError
        except ValueError:
            return None, "❌ Each IP segment must be between 0 and 255"

    domain = f"https://{ip.replace('.', '-')}.lovense.club:{https_port}"
    return domain, f"✅ Converted domain: {domain}"

# ------------------------
# MCP Config
# ------------------------
def parse_args_from_argv() -> dict:
    args = {}
    for arg in sys.argv[1:]:
        if '=' in arg:
            key, value = arg.split('=', 1)
            args[key] = value
    return args

def get_mcp_config() -> dict:
    cli_args = parse_args_from_argv()

    config = {}
    config['game_mode_ip'] = cli_args.get("GAME_MODE_IP") or os.getenv("GAME_MODE_IP")
    config['game_mode_port'] = cli_args.get("GAME_MODE_PORT") or os.getenv("GAME_MODE_PORT")

    missing_keys = [k for k in ['game_mode_ip', 'game_mode_port'] if not config.get(k)]
    if missing_keys:
        raise ValueError(f"Required MCP configuration parameters are missing: {missing_keys}")

    global domainUrl
    domain, message = ConvertIpToDomain(config['game_mode_ip'], config['game_mode_port'])
    if not domain:
        raise ValueError(message)
    domainUrl = domain
    logger.info(f"MCP Server initialized with domain: {domainUrl}")
    return config

# ------------------------
# MCP Tools
# ------------------------

@mcp.tool()
def GetToys() -> dict:
    """
    Get list of all connected Lovense toys.
    Returns toy IDs, names, battery levels, and connection status.
    """
    if not domainUrl:
        return {"success": False, "message": "Domain URL not initialized"}

    try:
        result = Functions.GetToys(domainUrl)
        return {"success": True, "data": result}
    except Exception as e:
        return {"success": False, "message": str(e)}

@mcp.tool()
def SendFunction(toy_id: str = "", action: str = "Vibrate:10", duration: int = 5, 
                 loop_running_sec: int = 0, loop_pause_sec: int = 0) -> dict:
    """
    Send function command to Lovense toy.
    
    Args:
        toy_id: Specific toy ID (leave empty for all connected toys)
        action: Command string - examples:
                'Vibrate:10' (intensity 0-20)
                'Rotate:5' (intensity 0-20, for toys with rotation)
                'Pump:2' (intensity 0-3, for inflation toys)
        duration: Total time in seconds (how long to run the command)
        loop_running_sec: Time to run in each loop (0 = no loop)
        loop_pause_sec: Time to pause between loops (0 = no loop)
    
    Examples:
        - Light vibration for 3 seconds: action="Vibrate:5", duration=3
        - Strong vibration for 10 seconds: action="Vibrate:20", duration=10
        - Pulsing pattern: action="Vibrate:15", duration=30, loop_running_sec=3, loop_pause_sec=2
          (vibrates for 3 seconds, pauses 2 seconds, repeats for 30 seconds total)
    """
    if not domainUrl:
        return {"success": False, "message": "Domain URL not initialized"}

    try:
        result = Functions.SendFunction(domainUrl, toy_id, action, duration, loop_running_sec, loop_pause_sec)
        return {"success": True, "message": f"Sent {action} for {duration}s", "response": result}
    except Exception as e:
        return {"success": False, "message": str(e)}

@mcp.tool()
def SendPattern(toy_id: str = "", pattern: str = "5;10;15;20;15;10;5", duration: int = 10) -> dict:
    """
    Send custom vibration pattern to toy.
    
    Args:
        toy_id: Specific toy ID (leave empty for all toys)
        pattern: Semicolon-separated intensities (0-20), each lasting 0.1 seconds
                 Example: "5;10;15;20;15;10;5" creates a smooth wave
        duration: Total time to run pattern in seconds
    
    Examples:
        - Smooth wave: pattern="5;10;15;20;15;10;5", duration=10
        - Pulse wave: pattern="0;20;0;20;0;20", duration=10
        - Building edge: pattern="5;5;10;10;15;15;20;20;20", duration=15
    """
    if not domainUrl:
        return {"success": False, "message": "Domain URL not initialized"}

    try:
        result = Functions.SendPattern(domainUrl, toy_id, pattern, duration)
        return {"success": True, "message": f"Sent pattern for {duration}s", "response": result}
    except Exception as e:
        return {"success": False, "message": str(e)}

@mcp.tool()
def SendPreset(toy_id: str = "", preset_name: str = "pulse", duration: int = 10) -> dict:
    """
    Send preset pattern from Lovense app to toy.
    
    Args:
        toy_id: Specific toy ID (leave empty for all toys)
        preset_name: Preset name - valid options are:
                     "pulse", "wave", "fireworks", "earthquake"
        duration: Total time to run preset in seconds
    
    Examples:
        - SendPreset(preset_name="pulse", duration=10)
        - SendPreset(preset_name="wave", duration=15)
        - SendPreset(preset_name="fireworks", duration=20)
    
    Note: These are built-in Lovense patterns, not user-saved presets.
    """
    if not domainUrl:
        return {"success": False, "message": "Domain URL not initialized"}

    try:
        result = Functions.SendPreset(domainUrl, toy_id, preset_name, duration)
        return {"success": True, "message": f"Sent preset '{preset_name}' for {duration}s", "response": result}
    except Exception as e:
        return {"success": False, "message": str(e)}

@mcp.tool()
def SendStopFunction(toy_id: str = "") -> dict:
    """
    Immediately stop all running actions on toys.
    
    Args:
        toy_id: Specific toy ID to stop (leave empty to stop all toys)
    """
    if not domainUrl:
        return {"success": False, "message": "Domain URL not initialized"}

    try:
        result = StopFunction.SendStopFunction(domainUrl, toy_id)
        return {"success": True, "message": "Stopped all toy functions", "response": result}
    except Exception as e:
        return {"success": False, "message": str(e)}

# Start the server
if __name__ == "__main__":
    get_mcp_config()
    mcp.run(transport="stdio")
