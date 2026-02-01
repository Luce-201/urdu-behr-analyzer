# Installation Guide for Urdu Poetry Behr Analyzer

This guide will help you set up and run the Urdu Poetry Behr Analyzer on your computer.

## Prerequisites

### 1. Python Installation

You need Python 3.8 or higher installed on your computer.

#### Check if Python is installed:
Open a terminal/command prompt and run:
```bash
python --version
```
or
```bash
python3 --version
```

#### If Python is not installed:

**Windows:**
1. Download Python from https://www.python.org/downloads/
2. Run the installer
3. **Important**: Check "Add Python to PATH" during installation
4. Choose "Install Now"

**Mac:**
```bash
# Using Homebrew
brew install python3
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt update
sudo apt install python3 python3-pip
```

### 2. pip (Python Package Manager)

pip usually comes with Python. Verify by running:
```bash
pip --version
```
or
```bash
pip3 --version
```

---

## Installation Steps

### Step 1: Download the Project Files

You should have these files:
- `app.py` - Main Streamlit application
- `behr_analyzer.py` - Core analysis engine
- `requirements.txt` - Python dependencies
- `test_analyzer.py` - Test script
- `run_app.sh` - Launch script (Mac/Linux)
- `run_app.bat` - Launch script (Windows)
- `README.md` - Full documentation
- `QUICKSTART.md` - Quick start guide
- `EXAMPLES.md` - Example couplets

Place all files in a single folder (e.g., `urdu-behr-analyzer`)

### Step 2: Open Terminal in Project Folder

**Windows:**
1. Open File Explorer
2. Navigate to the project folder
3. Click on the address bar and type `cmd`, press Enter
4. Or Shift+Right-click in the folder and select "Open PowerShell window here"

**Mac:**
1. Open Finder
2. Navigate to the project folder
3. Right-click the folder and select "Services > New Terminal at Folder"
4. Or drag the folder to the Terminal icon in Dock

**Linux:**
1. Open your file manager
2. Navigate to the project folder
3. Right-click and select "Open in Terminal"
4. Or use: `cd /path/to/urdu-behr-analyzer`

### Step 3: Install Dependencies

In the terminal, run:

```bash
pip install -r requirements.txt
```

or if that doesn't work:

```bash
pip3 install -r requirements.txt
```

or install manually:

```bash
pip install streamlit pandas
```

This will install:
- Streamlit (web interface framework)
- Pandas (data handling)

**Note**: Installation may take a few minutes.

### Step 4: Verify Installation

Run the test script to make sure everything is working:

```bash
python test_analyzer.py
```

You should see output showing syllable analysis and Behr identification.

---

## Running the Application

### Method 1: Using Launch Scripts (Easiest)

**Windows:**
- Double-click `run_app.bat`

**Mac/Linux:**
- Double-click `run_app.sh`
- Or in terminal: `./run_app.sh`

### Method 2: Using Command Line

Open terminal in the project folder and run:

```bash
streamlit run app.py
```

### What Happens Next:

1. Streamlit will start a local web server
2. Your default web browser will automatically open
3. The app will be accessible at `http://localhost:8501`
4. If the browser doesn't open automatically, copy the URL from the terminal

---

## Using the Application

### Basic Usage:

1. **Enter First Line**: Type or paste the first line of your Urdu couplet in Devanagari
2. **Enter Second Line**: Type or paste the second line
3. **Click "Analyze Couplet"**: Press the blue button
4. **View Results**: See the analysis below

### Understanding the Results:

The tool shows:
- **Syllables**: How each line breaks down
- **Weights (Vazn)**: Numbers below each syllable (1 = light, 2 = heavy)
- **Behr Name**: The identified meter
- **Arkaan**: The metrical feet pattern
- **Errors**: Highlighted syllables that don't match (if any)
- **Similarity Score**: How closely the text matches the identified Behr

### Example Couplets:

Click the "📖 Load Example Couplet" button in the app to see a working example.

Or try these from EXAMPLES.md:

**Iqbal's famous poem:**
```
सारे जहां से अच्छा हिन्दोस्तां हमारा
हम बुलबुले हैं इसकी ये गुलसितां हमारा
```

**Ghalib:**
```
दिल ही तो है न संग ओ ख़िश्त
दर्द से भर न आए क्यूं
```

---

## Troubleshooting

### Issue 1: "Python is not recognized"

**Solution:**
- Python is not in your system PATH
- Reinstall Python and check "Add Python to PATH"
- Or use the full path: `C:\Python39\python.exe` (adjust version)

### Issue 2: "streamlit: command not found"

**Solution:**
```bash
# Try installing with full path
python -m pip install streamlit

# Or use pip3
pip3 install streamlit

# Then run with
python -m streamlit run app.py
```

### Issue 3: "Permission denied" (Mac/Linux)

**Solution:**
```bash
# Make the script executable
chmod +x run_app.sh

# Then run
./run_app.sh
```

### Issue 4: Browser doesn't open automatically

**Solution:**
- Look in the terminal for a line like: "Local URL: http://localhost:8501"
- Copy that URL and paste it into your web browser

### Issue 5: Port already in use

**Solution:**
```bash
# Stop the existing Streamlit process
# Press Ctrl+C in the terminal

# Or specify a different port
streamlit run app.py --server.port 8502
```

### Issue 6: Wrong syllable weights

**Solution:**
- Double-check Devanagari spelling
- Use proper Urdu characters (क़, ख़, ग़, ज़, फ़)
- Some words may need special pronunciation in poetry
- The tool uses standard prosody rules; poetic context matters

### Issue 7: No matching Behr found

**Possible reasons:**
- The couplet may use a rare Behr not in the database
- There may be spelling/input errors
- The couplet might not be in proper meter
- Try known examples first to verify the tool is working

---

## Stopping the Application

To stop the Streamlit server:
- Press `Ctrl+C` in the terminal
- Or close the terminal window

---

## Advanced Configuration

### Changing the Port:
```bash
streamlit run app.py --server.port 8080
```

### Running on a different address:
```bash
streamlit run app.py --server.address 0.0.0.0
```

### Disabling auto-open browser:
```bash
streamlit run app.py --server.headless true
```

---

## System Requirements

- **OS**: Windows 7+, macOS 10.12+, or Linux
- **Python**: 3.8 or higher
- **RAM**: 2GB minimum, 4GB recommended
- **Disk Space**: ~500MB for Python and dependencies
- **Internet**: Required for initial installation only

---

## File Structure

```
urdu-behr-analyzer/
│
├── app.py                    # Main Streamlit UI
├── behr_analyzer.py          # Core analysis engine
├── requirements.txt          # Python dependencies
├── test_analyzer.py          # Test script
│
├── run_app.bat              # Windows launcher
├── run_app.sh               # Mac/Linux launcher
│
├── README.md                # Full documentation
├── QUICKSTART.md            # Quick start guide
├── EXAMPLES.md              # Example couplets
└── INSTALLATION.md          # This file
```

---

## Getting Help

1. **Read the documentation:**
   - README.md for detailed information
   - QUICKSTART.md for quick reference
   - EXAMPLES.md for sample couplets

2. **Check the sidebar** in the app for quick tips

3. **Run the test script** to verify installation:
   ```bash
   python test_analyzer.py
   ```

4. **Common issues** are usually related to:
   - Python not installed correctly
   - Missing dependencies
   - Incorrect input format

---

## What's Next?

After installation:
1. Read QUICKSTART.md for a quick tutorial
2. Try the examples in EXAMPLES.md
3. Experiment with your own couplets
4. Learn about Urdu prosody (Ilm-e-Aruz) to better understand the results

---

## Video Tutorial Placeholder

(You could create a video tutorial showing these steps and link it here)

---

## Support

For issues or questions:
- Check the Troubleshooting section above
- Review the documentation files
- Test with known working examples first

---

## Updates and Maintenance

To update dependencies in the future:
```bash
pip install --upgrade streamlit pandas
```

To check for issues:
```bash
python test_analyzer.py
```

---

**Congratulations!** 🎉

You're now ready to analyze Urdu poetry meters. Happy analyzing! 🌙

---

*Last updated: February 2026*
