# ShapeArabic
forensic behavior of Arabic text rendering across PowerShell, Word, and Notepad. It’s designed to be clear, reproducible, and empowering for multilingual developers and forensic analysts.

# 🧠 Arabic Text Rendering Across PowerShell, Word, and Notepad

Arabic script is context-sensitive and directionally complex. Its correct display depends on how each environment handles:

- **Unicode shaping** (joining characters based on position)
- **Bidirectional text logic** (RTL vs LTR)
- **Font rendering and fallback behavior**

This section documents how Arabic behaves when copied between PowerShell, Word, and Notepad—and why misrendering occurs.

---

## 🔍 Behavior Matrix

| Environment        | RTL Support | Unicode Shaping | Visual vs Logical Order | Font Rendering |
|--------------------|-------------|------------------|--------------------------|----------------|
| **PowerShell / CMD** | ❌ Minimal  | ❌ No shaping     | Shows **logical order** (raw character sequence) | Basic |
| **Notepad**         | ❌ Minimal  | ❌ No shaping     | Matches PowerShell (raw) | Basic |
| **Word**            | ✅ Full     | ✅ Contextual shaping | Shows **visual order** (correct Arabic layout) | Advanced |

---

## 🧩 Why Word May Misrender Arabic Copied from PowerShell

When Arabic text is **already visually correct** in PowerShell (e.g. manually reversed or shaped), Word **reinterprets** it using its own RTL engine:

> 🔁 Word assumes the text is in logical order and applies RTL shaping again—**reversing the already-correct layout**.

This happens because Word doesn’t inspect the visual correctness of the glyphs. It relies on Unicode semantics and applies bidirectional logic blindly.
<img src="Screenshot 2025-10-19 212035.png" />

---

## 🧪 Forensic Test: Is Your Arabic Structurally Sound?

To verify whether your Arabic string is semantically correct:

1. **Paste into Notepad**  
   - If it looks broken: the string is raw and unshaped.  
   - If it looks correct: it may be manually reversed or shaped.

2. **Paste into Word**  
   - If it looks correct: Word applied shaping heuristics.  
   - If it looks broken: Word misinterpreted already-shaped text.

3. **Inspect in VS Code or Unicode Inspector**  
   - Check character order and joining behavior.

---

## 🛠️ How to Prevent Misinterpretation in Word

✅ **Best Practices:**

- Always store Arabic in **logical order** (raw Unicode).
- Avoid manually reversing or shaping text for display.
- Use Unicode-compliant fonts (e.g. Arial, Traditional Arabic).
- Don’t copy shaped output from PowerShell—use the original string.

---

📸 Suggested Visuals
To enhance this section, consider adding:

Screenshot of Arabic in PowerShell (logical vs reversed)

Same string pasted into Word showing correct vs broken layout

Notepad showing raw Unicode rendering

VS Code with Unicode inspector highlighting character order

---
## 💡 Example

```powershell
# Logical order (correct for Word)
$text = "مرحبا بك"
Write-Output $text

# Visual order (looks correct in PowerShell, breaks in Word)
$reversed = -join ([array]::Reverse($text.ToCharArray()))
Write-Output $reversed
