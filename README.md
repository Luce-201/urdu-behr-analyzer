# Urdu Poetry Behr Analyzer

A comprehensive tool for analyzing the metrical patterns (Behr/بحر) of Urdu poetry written in Devanagari script.

## Features

- ✅ **Devanagari to ISO Transliteration**: Automatic conversion of Devanagari text to ISO transliteration
- ✅ **Syllable Analysis**: Breaks down text into syllables and calculates their weights
- ✅ **Behr Identification**: Identifies the Behr (meter) of couplets from 15+ common patterns
- ✅ **Visual Output**: Displays syllables and weights in an easy-to-read format (like the image you provided)
- ✅ **Error Detection**: Highlights syllables that break the expected pattern
- ✅ **Arkaan Breakdown**: Shows the metrical feet (arkaan) for each identified Behr
- ✅ **Couplet Validation**: Checks if both lines of a couplet follow the same Behr

## Supported Behrs

The tool currently supports 15 common Urdu Behrs:

### Behr-e-Hazaj Variants
1. Hazaj Musaddas Saalim
2. Hazaj Musamman Saalim
3. Hazaj Musamman Akhrab
4. Hazaj Musamman Akhrab Makfuuf Mahzuuf
5. Hazaj Musaddas Akhrab Makfuuf Mahzuuf

### Behr-e-Ramal Variants
6. Ramal Musamman Saalim
7. Ramal Musaddas Mahzuuf
8. Ramal Murabba Mahzuf Maqbuz Saalim

### Other Common Behrs
9. Mutaqaarib Musamman Saalim
10. Mutadaarik Musamman Saalim
11. Kaamil Musamman Saalim
12. Rajaz Musamman Saalim
13. Wafir Musamman Saalim
14. Muzaara Musamman Akhrab
15. Khafif Musaddas Makhbun Mahzuf Maqtu

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Steps

1. **Clone or download this repository**
   ```bash
   # If using git
   git clone <repository-url>
   cd urdu-behr-analyzer
   
   # Or simply download and extract the files
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Running the Application

1. **Start the Streamlit app**
   ```bash
   streamlit run app.py
   ```

2. **The app will open in your default web browser** (usually at `http://localhost:8501`)

3. **Enter your couplet:**
   - Type the first line (Misra-e-Uula) in Devanagari in the first text box
   - Type the second line (Misra-e-Sani) in Devanagari in the second text box
   - Click "Analyze Couplet"

4. **View the results:**
   - Syllable breakdown with weights displayed below each syllable
   - Behr identification with similarity score
   - Expected vs actual pattern comparison
   - Error highlighting for syllables that don't match the pattern
   - Arkaan (metrical feet) breakdown

### Example

Try this famous couplet by Ghalib:

**Line 1:** `दिल ही तो है न संग ओ ख़िश्त`  
**Line 2:** `दर्द से भर न आए क्यूं`

Or this one:

**Line 1:** `आह को चाहिए इक उम्र असर होते तक`  
**Line 2:** `कौन जीता है तेरी ज़ुल्फ़ के सर होने तक`

## How It Works

### 1. Devanagari to ISO Conversion
The tool converts Devanagari characters to ISO transliteration:
- Vowels: अ → a, आ → ā, इ → i, ई → ī, etc.
- Consonants: क → ka, ख → kha, ग → ga, etc.
- Special Urdu characters: क़ → q, ख़ → x, ग़ → ġ, etc.

### 2. Syllabification
The transliterated text is broken into syllables following Urdu prosody rules.

### 3. Weight Calculation
Each syllable is assigned a weight:
- **1 (Light/Laghu)**: Short vowel without consonant cluster
- **2 (Heavy/Guru)**: Long vowel OR short vowel + consonant(s)

Rules:
- Long vowels (ā, ī, ū, e, ai, o, au) = 2
- Short vowel + consonant(s) = 2
- Short vowel alone = 1

### 4. Pattern Matching
The weight sequence is compared against known Behr patterns to find:
- **Exact match**: Perfect alignment with a Behr
- **Closest match**: Best-fitting Behr with similarity score
- **Errors**: Positions where the pattern deviates

### 5. Arkaan Identification
For matched Behrs, the tool shows how the pattern breaks down into metrical feet (arkaan).

## Understanding the Output

### Syllable Visualization
```
Syllables:  ah    ko    chā   hi   ye    ik    um   ra    sar   ho   te    tak
Weights:     2     1     2     2    1     1     2    2     1     1    2     2     2
```

### Behr Information
- **Perfect Match (✓)**: The couplet exactly matches the Behr pattern
- **Closest Match (⚠)**: The couplet approximately matches with some errors
- **No Match (❌)**: No similar Behr pattern found

### Arkaan Display
Shows the metrical feet, for example:
```
faa'ilaatun    faa'ilaatun    faa'ilaatun
2-1-2-2        2-1-2-2        2-1-2-2
```

## File Structure

```
urdu-behr-analyzer/
├── app.py                 # Streamlit web interface
├── behr_analyzer.py       # Core analysis engine
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## Customization

### Adding New Behrs

To add more Behr patterns, edit the `BehrDatabase.get_all_behrs()` method in `behr_analyzer.py`:

```python
# Add a new Behr pattern
behrs.append(BehrPattern(
    name="Your Behr Name",
    arkaan_pattern=["arkaan1", "arkaan2", ...],
    weight_pattern=[1, 2, 2, 1, ...],  # Full pattern
    arkaan_weights=[[1, 2, 2], [1, ...], ...]  # Broken by arkaan
))
```

### Modifying Syllable Rules

Edit the `SyllableAnalyzer.calculate_weight()` method to adjust how syllable weights are calculated.

## Troubleshooting

### Issue: App doesn't start
- **Solution**: Make sure you've installed all requirements: `pip install -r requirements.txt`

### Issue: Incorrect syllable weights
- **Solution**: The tool uses standard Urdu prosody rules. Some words may need special handling for poetic pronunciation (like schwa deletion)

### Issue: No Behr matches
- **Solution**: The couplet might use a rare Behr not in the database, or there might be errors in the input

### Issue: Different Behrs for two lines
- **Solution**: For a valid couplet, both lines must be in the same Behr. This indicates an error in one or both lines.

## Technical Details

### Syllable Weight Rules (Taqti)

The tool follows classical Urdu prosody (Ilm-e-Aruz) rules:

1. **Short vowels** (a, i, u) = Light (1)
2. **Long vowels** (ā, ī, ū, e, ai, o, au) = Heavy (2)
3. **Short vowel + consonant cluster** = Heavy (2)
4. **Syllable ending in consonant** = Heavy (2)

### Supported Arkaan (Metrical Feet)

- fa'ūlun (1-2-2)
- fā'ilun (2-1-2)
- mafā'īlun (1-2-2-2)
- mustaf'ilun (2-2-1-2)
- fā'ilātun (2-1-2-2)
- mutafā'ilun (1-1-2-1-2)
- mafā'ilatun (1-2-1-1-2)
- And various modified forms (through Zihaaf)

## References

This tool is based on the classical system of Urdu/Persian/Arabic prosody (Ilm-e-Aruz/عروض), which categorizes poetic meters into Behrs composed of arkaan (metrical feet).

## Future Enhancements

- Support for more Behrs and variants
- Urdu script input (in addition to Devanagari)
- Audio playback of metrical rhythm
- Export analysis results to PDF
- Bulk analysis of multiple couplets
- Integration with Urdu poetry databases

## License

This project is provided as-is for educational and research purposes.

## Contributing

Suggestions and improvements are welcome! Areas for contribution:
- Additional Behr patterns
- Improved syllabification algorithms
- Better error detection
- UI/UX enhancements

## Contact

For questions or feedback about this tool, please open an issue in the repository.

---

**Note**: This tool is designed for educational purposes to help learn and understand Urdu poetry meters. While it strives for accuracy, poetic scansion can be subjective and context-dependent. Always verify results with traditional methods and expert guidance.
