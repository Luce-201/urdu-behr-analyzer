"""
Test script for Behr Analyzer
"""

from behr_analyzer import BehrAnalyzer

def test_analyzer():
    """Test the behr analyzer with sample couplets"""
    
    analyzer = BehrAnalyzer()
    
    print("=" * 80)
    print("URDU POETRY BEHR ANALYZER - TEST")
    print("=" * 80)
    print()
    
    # Test Case 1: Famous Ghalib couplet
    print("Test 1: Ghalib's couplet")
    print("-" * 80)
    line1 = "आह को चाहिए इक उम्र असर होते तक"
    line2 = "कौन जीता है तेरी ज़ुल्फ़ के सर होने तक"
    
    print(f"Line 1: {line1}")
    print(f"Line 2: {line2}")
    print()
    
    result1, result2 = analyzer.analyze_couplet(line1, line2)
    
    print("Line 1 Analysis:")
    print(f"  Syllables: {' | '.join(result1.syllables)}")
    print(f"  Weights:   {' | '.join(map(str, result1.weights))}")
    print(f"  Pattern:   {'-'.join(map(str, result1.weights))}")
    if result1.matched_behr:
        print(f"  Matched Behr: {result1.matched_behr.name}")
    elif result1.closest_behr:
        print(f"  Closest Behr: {result1.closest_behr.name} (Similarity: {result1.similarity_score:.1%})")
    print()
    
    print("Line 2 Analysis:")
    print(f"  Syllables: {' | '.join(result2.syllables)}")
    print(f"  Weights:   {' | '.join(map(str, result2.weights))}")
    print(f"  Pattern:   {'-'.join(map(str, result2.weights))}")
    if result2.matched_behr:
        print(f"  Matched Behr: {result2.matched_behr.name}")
    elif result2.closest_behr:
        print(f"  Closest Behr: {result2.closest_behr.name} (Similarity: {result2.similarity_score:.1%})")
    print()
    
    if result1.closest_behr and result2.closest_behr:
        if result1.closest_behr.name == result2.closest_behr.name:
            print(f"✓ Both lines match: {result1.closest_behr.name}")
        else:
            print("✗ Lines have different Behrs!")
    print()
    
    # Test Case 2: Another couplet
    print("\n" + "=" * 80)
    print("Test 2: Another Urdu couplet")
    print("-" * 80)
    line1 = "दिल ही तो है न संग ओ ख़िश्त"
    line2 = "दर्द से भर न आए क्यूं"
    
    print(f"Line 1: {line1}")
    print(f"Line 2: {line2}")
    print()
    
    result1, result2 = analyzer.analyze_couplet(line1, line2)
    
    print("Line 1 Analysis:")
    print(f"  Syllables: {' | '.join(result1.syllables)}")
    print(f"  Weights:   {' | '.join(map(str, result1.weights))}")
    print(f"  Pattern:   {'-'.join(map(str, result1.weights))}")
    if result1.matched_behr:
        print(f"  Matched Behr: {result1.matched_behr.name}")
        print(f"  Arkaan: {' + '.join(result1.matched_behr.arkaan_pattern)}")
    elif result1.closest_behr:
        print(f"  Closest Behr: {result1.closest_behr.name} (Similarity: {result1.similarity_score:.1%})")
        if result1.errors:
            print(f"  Errors: {len(result1.errors)} position(s)")
    print()
    
    print("Line 2 Analysis:")
    print(f"  Syllables: {' | '.join(result2.syllables)}")
    print(f"  Weights:   {' | '.join(map(str, result2.weights))}")
    print(f"  Pattern:   {'-'.join(map(str, result2.weights))}")
    if result2.matched_behr:
        print(f"  Matched Behr: {result2.matched_behr.name}")
        print(f"  Arkaan: {' + '.join(result2.matched_behr.arkaan_pattern)}")
    elif result2.closest_behr:
        print(f"  Closest Behr: {result2.closest_behr.name} (Similarity: {result2.similarity_score:.1%})")
        if result2.errors:
            print(f"  Errors: {len(result2.errors)} position(s)")
    print()
    
    # Test Case 3: Test transliteration
    print("\n" + "=" * 80)
    print("Test 3: Devanagari to ISO Transliteration")
    print("-" * 80)
    
    from behr_analyzer import DevanagariToISO
    
    test_words = [
        "आह",
        "चाहिए",
        "उम्र",
        "असर",
        "ज़ुल्फ़",
        "दिल",
        "संग",
        "ख़िश्त"
    ]
    
    for word in test_words:
        iso = DevanagariToISO.convert(word)
        print(f"  {word:15} → {iso}")
    
    print()
    print("=" * 80)
    print("Tests completed!")
    print("=" * 80)


if __name__ == "__main__":
    test_analyzer()
