# Quick Start Guide

## Getting Started in 3 Steps

### Step 1: Install Python Dependencies

Open a terminal/command prompt in this folder and run:

```bash
pip install -r requirements.txt
```

### Step 2: Run the Application

```bash
streamlit run app.py
```

### Step 3: Use the Tool

1. The app will open in your web browser automatically
2. Enter your Urdu couplet in Devanagari script
3. Click "Analyze Couplet" to see the results!

## Example Couplets to Try

### Example 1: Ghalib
```
Line 1: आह को चाहिए इक उम्र असर होते तक
Line 2: कौन जीता है तेरी ज़ुल्फ़ के सर होने तक
```

### Example 2: Ghalib
```
Line 1: दिल ही तो है न संग ओ ख़िश्त
Line 2: दर्द से भर न आए क्यूं
```

### Example 3: Iqbal
```
Line 1: सारे जहां से अच्छा हिन्दोस्तां हमारा
Line 2: हम बुलबुले हैं इसकी ये गुलसितां हमारा
```

## Understanding the Output

The tool will show you:

1. **Syllables**: How the text is broken down
2. **Weights**: The metrical weight of each syllable (1 = light, 2 = heavy)
3. **Behr Name**: The identified meter (e.g., "Behr-e-Hazaj Musamman Akhrab")
4. **Arkaan**: The metrical feet that make up the pattern
5. **Errors**: If any, which syllables don't match the expected pattern

## Troubleshooting

### If the app doesn't start:
```bash
# Make sure Streamlit is installed
pip install streamlit

# Try running again
streamlit run app.py
```

### If you see import errors:
```bash
# Reinstall all dependencies
pip install -r requirements.txt
```

### If the browser doesn't open automatically:
- Look for a URL in the terminal (usually http://localhost:8501)
- Copy and paste it into your web browser

## Tips for Best Results

1. **Use proper Devanagari spelling** - especially for Urdu-specific sounds like:
   - क़ (qa), ख़ (kha), ग़ (gha), ज़ (za), फ़ (fa)

2. **Both lines should be from the same couplet** - they should follow the same Behr

3. **Check for typos** - incorrect spelling can affect syllabification

4. **Try the example button** - to see how it works with a known couplet

## Need Help?

- Read the full README.md for detailed documentation
- Check the sidebar in the app for quick reference
- Run `python test_analyzer.py` to verify installation

Enjoy analyzing Urdu poetry! 🌙
