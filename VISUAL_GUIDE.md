# How the Behr Analyzer Works - Visual Guide

## Overview Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                    USER INPUT (Devanagari)                      │
│                                                                 │
│  Line 1: दिल ही तो है न संग ओ ख़िश्त                          │
│  Line 2: दर्द से भर न आए क्यूं                               │
└─────────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────────┐
│               STEP 1: Devanagari → ISO Conversion               │
│                                                                 │
│  Line 1: dil hī to hai na saṃg o xišt                          │
│  Line 2: dard se bhar na āe kyūṃ                               │
└─────────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────────┐
│               STEP 2: Syllabification                           │
│                                                                 │
│  Line 1: di | la | hī | to | hai | na | saṃ | ga | o | xiś | ta│
│  Line 2: dar | da | se | bha | ra | na | āe | kyūṃ             │
└─────────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────────┐
│            STEP 3: Calculate Syllable Weights                   │
│                                                                 │
│  Line 1:  1 | 1 | 2 | 2 | 2 | 1 | 2 | 1 | 2 | 2 | 1            │
│  Line 2:  2 | 1 | 2 | 1 | 1 | 1 | 2 | 2                        │
│                                                                 │
│  Rules:                                                         │
│  • Long vowel (ā, ī, ū, e, ai, o, au) = 2                      │
│  • Short vowel + consonant = 2                                  │
│  • Short vowel alone = 1                                        │
└─────────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────────┐
│              STEP 4: Pattern Matching                           │
│                                                                 │
│  Compare with Behr Database (15+ patterns)                      │
│                                                                 │
│  Pattern: 1-1-2-2-2-1-2-1-2-2-1                                 │
│                                                                 │
│  Search for:                                                    │
│  ✓ Exact match                                                  │
│  ✓ Closest match (if no exact)                                 │
│  ✓ Calculate similarity score                                   │
└─────────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────────┐
│            STEP 5: Identify Arkaan (Metrical Feet)              │
│                                                                 │
│  Break pattern into arkaan:                                     │
│                                                                 │
│  Example: 2-1-2-2 | 2-1-2-2 | 2-1-2                            │
│           ↓         ↓         ↓                                 │
│       fā'ilātun  fā'ilātun  fā'ilun                            │
│                                                                 │
│  Behr: Ramal Musaddas Mahzuuf                                   │
└─────────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────────┐
│               STEP 6: Error Detection                           │
│                                                                 │
│  Compare actual vs expected:                                    │
│                                                                 │
│  Expected: 2-1-2-2 | 2-1-2-2 | 2-1-2                           │
│  Actual:   2-1-2-2 | 1-1-2-2 | 2-1-2                           │
│            ✓        ✗        ✓                                 │
│                     ↑                                           │
│                  Error at position 5                            │
└─────────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────────┐
│                  OUTPUT TO USER                                 │
│                                                                 │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │ Line 1: दिल ही तो है न संग ओ ख़िश्त                    │   │
│  │                                                         │   │
│  │ Syllables:  di  la  hī  to  hai na saṃ ga  o  xiś ta   │   │
│  │ Weights:     1   1   2   2   2  1   2  1  2   2  1     │   │
│  │                                                         │   │
│  │ Closest Behr: Behr-e-Mutadaarik Musamman Saalim        │   │
│  │ Similarity: 63.9%                                       │   │
│  │                                                         │   │
│  │ Expected: 2-1-2 | 2-1-2 | 2-1-2 | 2-1-2                │   │
│  │ Actual:   1-1-2 | 2-2-1 | 2-1-2 | 2-1                  │   │
│  │           ✗      ✗      ✓      ✗                      │   │
│  │                                                         │   │
│  │ Arkaan: fā'ilun fā'ilun fā'ilun fā'ilun               │   │
│  │         2-1-2   2-1-2   2-1-2   2-1-2                  │   │
│  └─────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
```

## Weight Calculation Examples

### Example 1: Light Syllable (1)
```
Syllable: "ka" (क)
Breakdown: k + a
           ↓   ↓
        consonant + short vowel alone
Result: Weight = 1 (Light)
```

### Example 2: Heavy Syllable (2) - Long Vowel
```
Syllable: "kā" (का)
Breakdown: k + ā
           ↓   ↓
        consonant + long vowel
Result: Weight = 2 (Heavy)
```

### Example 3: Heavy Syllable (2) - Consonant Cluster
```
Syllable: "kar" (कर्)
Breakdown: k + a + r
           ↓   ↓   ↓
        consonant + short vowel + consonant
Result: Weight = 2 (Heavy)
```

## Arkaan Visualization

```
┌──────────────────────────────────────────────────────────────┐
│                      Basic Arkaan                            │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│  fa'ūlun      → 1-2-2         [Mutaqaarib]                  │
│  fā'ilun      → 2-1-2         [Mutadaarik]                  │
│  mafā'īlun    → 1-2-2-2       [Hazaj]                       │
│  mustaf'ilun  → 2-2-1-2       [Rajaz]                       │
│  fā'ilātun    → 2-1-2-2       [Ramal]                       │
│  mutafā'ilun  → 1-1-2-1-2     [Kaamil]                      │
│  mafā'ilatun  → 1-2-1-1-2     [Wafir]                       │
│                                                              │
└──────────────────────────────────────────────────────────────┘
```

## Behr Composition Example

```
┌──────────────────────────────────────────────────────────────┐
│         Behr-e-Ramal Musamman Saalim                         │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│  Full Pattern (one line):                                    │
│  ┌──────────┬──────────┬──────────┬──────────┐             │
│  │fā'ilātun │fā'ilātun │fā'ilātun │fā'ilātun │             │
│  │2-1-2-2   │2-1-2-2   │2-1-2-2   │2-1-2-2   │             │
│  └──────────┴──────────┴──────────┴──────────┘             │
│                                                              │
│  Complete weight pattern: 2-1-2-2-2-1-2-2-2-1-2-2-2-1-2-2   │
│                                                              │
│  Name breakdown:                                             │
│  • "Ramal" = Based on fā'ilātun arkaan                      │
│  • "Musamman" = 8 arkaan total (4 per line)                 │
│  • "Saalim" = Pure form, no modifications                   │
│                                                              │
└──────────────────────────────────────────────────────────────┘
```

## UI Layout

```
┌─────────────────────────────────────────────────────────────────┐
│    🌙 Urdu Poetry Behr Analyzer 🌙                              │
│    Analyze the metrical pattern (Behr) of your Urdu couplets   │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│ ┌──────────────────────────┐ ┌──────────────────────────┐      │
│ │ First Line:              │ │ Second Line:             │      │
│ │ [दिल ही तो है...]       │ │ [दर्द से भर...]        │      │
│ └──────────────────────────┘ └──────────────────────────┘      │
│                                                                 │
│        [🔍 Analyze Couplet] [📖 Load Example]                   │
│                                                                 │
├─────────────────────────────────────────────────────────────────┤
│                    📊 Analysis Results                          │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│ Line 1                          Line 2                          │
│ ┌─────────────────────┐        ┌─────────────────────┐         │
│ │ Syllables Display   │        │ Syllables Display   │         │
│ │ [di][la][hī]...     │        │ [dar][da][se]...    │         │
│ │                     │        │                     │         │
│ │ Weights Display     │        │ Weights Display     │         │
│ │ [1][1][2]...        │        │ [2][1][2]...        │         │
│ └─────────────────────┘        └─────────────────────┘         │
│                                                                 │
├─────────────────────────────────────────────────────────────────┤
│                   🎯 Behr Identification                        │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│ Line 1                          Line 2                          │
│ ┌─────────────────────┐        ┌─────────────────────┐         │
│ │ ⚠ Closest Match     │        │ ⚠ Closest Match     │         │
│ │ Behr Name           │        │ Behr Name           │         │
│ │ Similarity: 63.9%   │        │ Similarity: 58.6%   │         │
│ │                     │        │                     │         │
│ │ Expected Pattern    │        │ Expected Pattern    │         │
│ │ Actual Pattern      │        │ Actual Pattern      │         │
│ │                     │        │                     │         │
│ │ Arkaan Breakdown    │        │ Arkaan Breakdown    │         │
│ │ [arkaan][arkaan]    │        │ [arkaan][arkaan]    │         │
│ │                     │        │                     │         │
│ │ Errors Detected     │        │ Errors Detected     │         │
│ └─────────────────────┘        └─────────────────────┘         │
│                                                                 │
├─────────────────────────────────────────────────────────────────┤
│                      Comparison Table                           │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  Line  │ Pattern         │ Syllables │ Matched Behr │ Similar. │
│ ───────┼─────────────────┼───────────┼──────────────┼──────────│
│  1     │ 1-1-2-2-2...    │    11     │ None         │  63.9%   │
│  2     │ 2-1-2-1-1...    │     8     │ None         │  58.6%   │
│                                                                 │
│  ⚠ Lines match different Behrs - not a valid couplet!          │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

## Sidebar Information

```
┌──────────────────────────┐
│     ℹ️ About             │
├──────────────────────────┤
│                          │
│ How to use:              │
│ 1. Enter couplet         │
│ 2. Click Analyze         │
│ 3. View results          │
│                          │
├──────────────────────────┤
│   📚 Common Behrs        │
├──────────────────────────┤
│                          │
│ • Hazaj (1-2-2-2)        │
│ • Ramal (2-1-2-2)        │
│ • Mutaqaarib (1-2-2)     │
│ • Mutadaarik (2-1-2)     │
│ • Kaamil (1-1-2-1-2)     │
│ • Rajaz (2-2-1-2)        │
│                          │
├──────────────────────────┤
│      💡 Example          │
├──────────────────────────┤
│                          │
│ दिल ही तो है न          │
│ संग ओ ख़िश्त            │
│                          │
└──────────────────────────┘
```

## Color Coding

```
┌─────────────────────────────────────────┐
│          Visual Indicators              │
├─────────────────────────────────────────┤
│                                         │
│  ✓ Green = Perfect match                │
│  ⚠ Orange = Closest match               │
│  ✗ Red = Error/No match                 │
│                                         │
│  [Normal syllable]   = Correct          │
│  [Error syllable]    = Incorrect        │
│     ^^^ red bg                          │
│                                         │
│  [arkaan box] = Green border            │
│                                         │
└─────────────────────────────────────────┘
```

---

This visual guide shows the complete workflow of the Behr Analyzer from input to output!
