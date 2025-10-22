# 🎨 Lovense Pattern Cookbook

Creative patterns and combinations you can ask Claude to run!

## 📚 Understanding Patterns

Patterns are semicolon-separated intensity values (0-20), where each value lasts **0.1 seconds**.

**Example:** `"5;10;15"` = 5 for 0.1s, then 10 for 0.1s, then 15 for 0.1s (total 0.3s)

---

## 🌊 Basic Patterns

### Gentle Wave
```
Pattern: "3;5;7;10;7;5;3"
Duration: 8 seconds
Vibe: Soft ocean wave, relaxing
```

### Medium Wave
```
Pattern: "5;10;15;20;15;10;5"
Duration: 10 seconds
Vibe: Standard rolling sensation
```

### Intense Wave
```
Pattern: "10;15;18;20;20;18;15;10"
Duration: 10 seconds
Vibe: Powerful surge
```

---

## 💓 Pulse Patterns

### Slow Heartbeat
```
Pattern: "0;15;20;15;0;0;0;0;0;0"
Duration: 15 seconds
Vibe: Thump... thump... thump...
```

### Racing Heart
```
Pattern: "0;18;0;18;0;18"
Duration: 10 seconds
Vibe: Quick pulses
```

### Double Beat
```
Pattern: "0;15;0;15;0;0;0;20;0;0"
Duration: 12 seconds
Vibe: thump-thump... THUMP... repeat
```

---

## 🔥 Escalation Patterns

### Slow Build
```
Pattern: "3;3;5;5;7;7;10;10;12;12;15;15;18;18;20;20"
Duration: 20 seconds
Vibe: Gradual climb to peak
```

### Edge Builder
```
Pattern: "5;5;10;10;15;15;18;18;20;20;20"
Duration: 15 seconds
Vibe: Steady climb, hold at peak
```

### Tease Build
```
Pattern: "5;10;5;10;15;5;10;15;20"
Duration: 12 seconds
Vibe: Up and down, then peak
```

---

## ⚡ Intense Patterns

### Lightning Strike
```
Pattern: "0;0;0;20;0;0;0;20;0;0"
Duration: 5 seconds
Vibe: Sudden jolts
```

### Earthquake
```
Pattern: "10;20;5;18;12;20;8;15"
Duration: 8 seconds
Vibe: Chaotic intensity
```

### Avalanche
```
Pattern: "20;18;16;14;12;10;8;5;3;0"
Duration: 8 seconds
Vibe: Intense drop-off
```

---

## 🎭 Rhythmic Patterns

### Morse Code "SOS"
```
Pattern: "15;0;15;0;15;0;0;20;0;20;0;20;0;0;15;0;15;0;15"
Duration: 10 seconds
Vibe: ... --- ... (distress optional 😏)
```

### Dance Beat
```
Pattern: "10;0;15;0;10;0;20;0"
Duration: 12 seconds
Vibe: Club rhythm
```

### Gallop
```
Pattern: "12;0;12;0;20;0;0;0"
Duration: 10 seconds
Vibe: ta-ta-TUM... ta-ta-TUM...
```

---

## 🌈 Creative Combinations

### The Tease
```
Step 1: Pattern "5;10;15;18" for 8 seconds
Step 2: Stop for 3 seconds  
Step 3: Pattern "18;20;20;20" for 5 seconds
```

### The Roller Coaster
```
Step 1: Slow build pattern for 15 seconds
Step 2: Lightning pattern for 5 seconds
Step 3: Wave pattern for 10 seconds
Step 4: Avalanche pattern for 8 seconds
```

### The Edger (Advanced)
```
Use SendFunction with loops:
- action: "Vibrate:18"
- duration: 60
- loop_running_sec: 8
- loop_pause_sec: 4
Result: 8 seconds on, 4 seconds off, edging torture
```

---

## 🎯 Using Preset Patterns

Claude can also use built-in Lovense presets:

### Available Presets
- **pulse**: Quick rhythmic pulses
- **wave**: Smooth rolling sensation
- **fireworks**: Chaotic bursts
- **earthquake**: Intense random vibrations

**Example prompts:**
- "Run the pulse preset for 10 seconds"
- "Use the wave preset"
- "Try fireworks for 15 seconds"

---

## 🔄 Loop Magic

Use `SendFunction` with loop parameters for repeating rhythms:

### Breathing Exercise
```
- action: "Vibrate:10"
- duration: 60
- loop_running_sec: 4
- loop_pause_sec: 4
Result: 4 seconds on, 4 seconds off (like breathing)
```

### Countdown Tease
```
- action: "Vibrate:15"
- duration: 30
- loop_running_sec: 3
- loop_pause_sec: 1
Result: Steady 3-on, 1-off rhythm
```

### Denial Pattern
```
- action: "Vibrate:18"
- duration: 120
- loop_running_sec: 10
- loop_pause_sec: 5
Result: Long buildup, short break, repeat (frustrating!)
```

---

## 💡 Tips for Pattern Creation

1. **Start low**: Test patterns at lower intensities first
2. **Short sequences**: 5-10 values repeat naturally with duration
3. **Use pauses**: Include 0s for rhythm breaks
4. **Combine techniques**: Mix patterns, presets, and loops
5. **Build progressively**: Start gentle, increase gradually

---

## 🎮 Example Conversations

**Simple:**
> "Give me a gentle wave pattern for 10 seconds"

**Creative:**
> "Create a pattern that starts soft, builds slowly, then has a sudden intense burst at the end"

**Specific:**
> "Run pattern 5;10;15;20;15;10;5 for 15 seconds"

**Complex:**
> "I want a 2-minute experience: start with a slow wave, then pulse for 30 seconds, then edge me with 8 seconds on, 4 seconds off"

**With presets:**
> "Use the earthquake preset, but only for 5 seconds"

---

## ⚠️ Safety Reminders

- Always start with lower intensities
- Have a safe word/gesture ready
- Keep your phone accessible for manual stop
- `SendStopFunction` is your emergency brake
- Stay hydrated during longer sessions
- Listen to your body

---

## 🌟 Get Creative!

These are just starting points. Ask Claude to:
- Combine patterns
- Create custom sequences
- Match rhythms to music
- Build based on your preferences
- Experiment and discover what works for you!

Remember: Claude can improvise and create patterns on the fly based on what you describe. The sky's the limit! ✨
