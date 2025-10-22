# ⚡ QUICK START CHECKLIST

## Before You Start
- [ ] Python 3.10+ installed
- [ ] Claude Desktop installed
- [ ] Lovense Remote app on phone
- [ ] Toy connected to Remote app

## Setup Steps (5 minutes)

### 1. Phone Setup
- [ ] Open Lovense Remote app
- [ ] Go to Settings → Game Mode
- [ ] Turn ON Game Mode
- [ ] Write down your **IP address**: ________________
- [ ] Write down your **HTTPS Port** (usually 30010): ________________

### 2. Computer Setup
- [ ] Unzip the MCP package to a folder you'll remember
- [ ] Open terminal/command prompt in that folder
- [ ] Run: `pip install -r requirements.txt`
- [ ] Wait for installation to complete

### 3. Claude Desktop Configuration
- [ ] Close Claude Desktop completely
- [ ] Find your config file:
  - **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
  - **Mac**: `~/Library/Application Support/Claude/claude_desktop_config.json`
  - **Linux**: `~/.config/Claude/claude_desktop_config.json`
  
- [ ] Open it in a text editor (Notepad/TextEdit/etc)
- [ ] Copy the config from `config_template.json`
- [ ] Replace `YOUR_IP_HERE` with your actual IP
- [ ] Replace `YOUR_PATH_HERE` with the full path to RemoteMCP.py
- [ ] Save the file
- [ ] Make sure the JSON is valid (no missing commas or brackets!)

### 4. Test It!
- [ ] Open Claude Desktop
- [ ] Look for 🔌 icon - should show "lovense-remote"
- [ ] Start a new chat
- [ ] Say: "Check if my Lovense toy is connected"
- [ ] If you see your toy info - YOU'RE DONE! 🎉

## If Something Goes Wrong

**No MCP server showing:**
- Check Python is installed: `python --version`
- Verify file path in config is absolute (full path from C:\ or / root)
- Look at Claude logs: Help → View Logs

**Connection errors:**
- Phone and computer on same WiFi?
- Game Mode still enabled?
- IP address correct?
- Firewall blocking port 30010?

**Commands not working:**
- Make sure you have v5 (the fixed version)
- Check toy is actually connected in Remote app
- Try restart Remote app

## First Commands to Try

1. "Show me what toys are connected"
2. "Give me a gentle vibration for 3 seconds"
3. "Run the pulse preset for 5 seconds"
4. "Stop"

## Ready for More?

Check out `README.md` for:
- Pattern examples
- Advanced loop usage
- Troubleshooting details
- Safety tips

---

**Need Help?** Check the full README.md file!
