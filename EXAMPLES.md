# Example Couplets for Testing

This document contains various Urdu couplets in Devanagari script that you can use to test the Behr Analyzer.

## Example 1: Ghalib - Behr-e-Hazaj

### Couplet
```
दिल ही तो है न संग ओ ख़िश्त
दर्द से भर न आए क्यूं
```

**Poet**: Mirza Ghalib  
**Expected Behr**: Behr-e-Hazaj Musaddas Akhrab Makfuuf Mahzuuf

### Transliteration & Pattern
```
Line 1: dil hī to hai na saṃg o xišt
Line 2: dard se bhar na āe kyūṃ

Pattern: Should follow maf'ūlu mafā'īlu fa'ūlun (2-2-1 1-2-2-1 1-2-2)
```

---

## Example 2: Ghalib - Famous Sher

### Couplet
```
आह को चाहिए इक उम्र असर होते तक
कौन जीता है तेरी ज़ुल्फ़ के सर होने तक
```

**Poet**: Mirza Ghalib  
**Behr**: Check what the analyzer finds!

---

## Example 3: Allama Iqbal - Behr-e-Muzaara

### Couplet
```
सारे जहां से अच्छा हिन्दोस्तां हमारा
हम बुलबुले हैं इसकी ये गुलसितां हमारा
```

**Poet**: Allama Iqbal  
**Expected Behr**: Behr-e-Muzaara Musamman Akhrab

### Pattern
```
Pattern: maf'ūlu fā'ilātun maf'ūlu fā'ilātun
        2-2-1  2-1-2-2    2-2-1  2-1-2-2
```

---

## Example 4: Momin Khan Momin - Behr-e-Kaamil

### Couplet
```
वो जो हम में तुम में क़रार था
तुम्हें याद हो कि न याद हो
```

**Poet**: Momin Khan Momin  
**Expected Behr**: Behr-e-Kaamil Musamman Saalim

### Pattern
```
Pattern: mutafā'ilun mutafā'ilun mutafā'ilun mutafā'ilun
        1-1-2-1-2  1-1-2-1-2  1-1-2-1-2  1-1-2-1-2
```

---

## Example 5: Jigar Moradabadi - Behr-e-Hazaj

### Couplet
```
क्या हुस्न ने समझा है क्या इश्क़ ने जाना है
हम ख़ाकनशीनों की ठोकर में ज़माना है
```

**Poet**: Jigar Moradabadi  
**Expected Behr**: Behr-e-Hazaj Musamman Akhrab

### Pattern
```
Pattern: maf'ūlu mafā'īlun maf'ūlu mafā'īlun
        2-2-1  1-2-2-2    2-2-1  1-2-2-2
```

---

## Example 6: Faiz Ahmad Faiz - Behr-e-Ramal

### Couplet
```
गुलों में रंग भरे बादे नौबहार चले
चले भी आओ कि गुलशन का कारोबार चले
```

**Poet**: Faiz Ahmad Faiz  
**Expected Behr**: Behr-e-Ramal

---

## Example 7: Mir Taqi Mir - Behr-e-Hazaj

### Couplet
```
इश्क़ ने मीर को पिस्तां बनाया
आसमाँ ने यह सुना जो ख़ाक हो गए
```

**Poet**: Mir Taqi Mir  
**Expected Behr**: Behr-e-Hazaj

---

## Example 8: Simple Test Pattern

### Couplet with Clear Pattern
```
चल दिये हम तो चल दिये बेकरार
अब तेरे क़दमों से दूर जाएंगे
```

This is for testing basic syllabification and pattern recognition.

---

## Tips for Entering Couplets

1. **Urdu-specific characters in Devanagari:**
   - क़ (qaf) - not क
   - ख़ (khe) - not ख
   - ग़ (ghain) - not ग
   - ज़ (ze) - not ज
   - फ़ (fe) - not फ

2. **Long vowels:**
   - Use ा for ā (e.g., आ, का, सा)
   - Use ी for ī (e.g., की, मी)
   - Use ू for ū (e.g., कू, बू)

3. **Nasalization:**
   - Use ं for nasal sounds (e.g., हैं, मैं)
   - Use ँ for chandrabindu when needed

4. **Common mistakes to avoid:**
   - Don't mix Hindi and Urdu pronunciations
   - Pay attention to schwa deletion (inherent 'a' sound)
   - Remember that in poetry, pronunciation may differ from normal speech

---

## Understanding Syllable Weights

### Light (Laghu) = 1
- Short vowel alone: ka, ja, na
- Short vowel + single consonant at word end in some cases

### Heavy (Guru) = 2
- Long vowels: kā, jī, nū, ke, ko
- Short vowel + consonant cluster: kar, jan
- Syllables ending in consonants: pak, dal

---

## Common Behrs Quick Reference

1. **Hazaj** - Based on mafā'īlun (1-2-2-2)
2. **Ramal** - Based on fā'ilātun (2-1-2-2)
3. **Mutaqaarib** - Based on fa'ūlun (1-2-2)
4. **Mutadaarik** - Based on fā'ilun (2-1-2)
5. **Kaamil** - Based on mutafā'ilun (1-1-2-1-2)
6. **Rajaz** - Based on mustaf'ilun (2-2-1-2)
7. **Wafir** - Based on mafā'ilatun (1-2-1-1-2)
8. **Muzaara** - Composite using maf'ūlu (2-2-1) and fā'ilātun (2-1-2-2)

---

## Testing Strategy

1. **Start with Example 3 (Iqbal)** - It's very well-known and has a clear pattern
2. **Try Example 1 (Ghalib)** - To test error detection
3. **Experiment with your own couplets** - Compare with known patterns
4. **Check if both lines match** - Valid couplets must have the same Behr

Happy analyzing! 🌙
