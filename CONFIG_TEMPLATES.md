# Claude Desktop Config Templates

Copy the appropriate template below and paste it into your `claude_desktop_config.json` file.

⚠️ **IMPORTANT**: Replace the parts marked with `YOUR_IP_HERE` and `YOUR_PATH_HERE` with your actual values!

---

## Windows Template

```json
{
  "mcpServers": {
    "lovense-remote": {
      "command": "python",
      "args": [
        "C:\\Users\\YOUR_USERNAME\\Documents\\LovenseMCP\\local.mcpb.lovense.lovense-remotemcp\\RemoteMCP.py",
        "GAME_MODE_IP=192.168.1.167",
        "GAME_MODE_PORT=30010"
      ]
    }
  }
}
```

**Change these:**
- `YOUR_USERNAME` → Your Windows username
- `192.168.1.167` → Your IP from Lovense Remote app
- `30010` → Your HTTPS port (usually 30010)

**Example filled in:**
```json
{
  "mcpServers": {
    "lovense-remote": {
      "command": "python",
      "args": [
        "C:\\Users\\Sarah\\Documents\\LovenseMCP\\local.mcpb.lovense.lovense-remotemcp\\RemoteMCP.py",
        "GAME_MODE_IP=192.168.1.105",
        "GAME_MODE_PORT=30010"
      ]
    }
  }
}
```

---

## Mac Template

```json
{
  "mcpServers": {
    "lovense-remote": {
      "command": "python3",
      "args": [
        "/Users/YOUR_USERNAME/Documents/LovenseMCP/local.mcpb.lovense.lovense-remotemcp/RemoteMCP.py",
        "GAME_MODE_IP=192.168.1.167",
        "GAME_MODE_PORT=30010"
      ]
    }
  }
}
```

**Change these:**
- `YOUR_USERNAME` → Your Mac username
- `192.168.1.167` → Your IP from Lovense Remote app
- `30010` → Your HTTPS port (usually 30010)

**Example filled in:**
```json
{
  "mcpServers": {
    "lovense-remote": {
      "command": "python3",
      "args": [
        "/Users/alex/Documents/LovenseMCP/local.mcpb.lovense.lovense-remotemcp/RemoteMCP.py",
        "GAME_MODE_IP=192.168.1.105",
        "GAME_MODE_PORT=30010"
      ]
    }
  }
}
```

---

## Linux Template

```json
{
  "mcpServers": {
    "lovense-remote": {
      "command": "python3",
      "args": [
        "/home/YOUR_USERNAME/Documents/LovenseMCP/local.mcpb.lovense.lovense-remotemcp/RemoteMCP.py",
        "GAME_MODE_IP=192.168.1.167",
        "GAME_MODE_PORT=30010"
      ]
    }
  }
}
```

**Change these:**
- `YOUR_USERNAME` → Your Linux username
- `192.168.1.167` → Your IP from Lovense Remote app
- `30010` → Your HTTPS port (usually 30010)

**Example filled in:**
```json
{
  "mcpServers": {
    "lovense-remote": {
      "command": "python3",
      "args": [
        "/home/jordan/Documents/LovenseMCP/local.mcpb.lovense.lovense-remotemcp/RemoteMCP.py",
        "GAME_MODE_IP=192.168.1.105",
        "GAME_MODE_PORT=30010"
      ]
    }
  }
}
```

---

## 🔍 Finding Your File Path

### Windows
1. Navigate to the folder in File Explorer
2. Hold Shift and right-click the `RemoteMCP.py` file
3. Select "Copy as path"
4. Paste into config (and change `\` to `\\`)

### Mac/Linux
1. Navigate to the folder in Terminal
2. Drag the `RemoteMCP.py` file into Terminal
3. The full path appears - copy it!

---

## 💡 Tips

1. **JSON is picky!** Make sure all your brackets and commas match
2. **Test your config** with a JSON validator online if unsure
3. **Already have MCPs?** Add this as another entry in "mcpServers"
4. **Restart required:** Close Claude Desktop completely after saving

---

## If You Already Have Other MCPs

If your config already has other MCP servers, just add the lovense-remote entry:

```json
{
  "mcpServers": {
    "some-other-mcp": {
      "command": "...",
      "args": ["..."]
    },
    "lovense-remote": {
      "command": "python3",
      "args": [
        "/path/to/RemoteMCP.py",
        "GAME_MODE_IP=192.168.1.167",
        "GAME_MODE_PORT=30010"
      ]
    }
  }
}
```

Note the **comma** after the first MCP entry!
