"""
Urdu Poetry Behr (Meter) Analyzer
Analyzes the metrical pattern of Urdu couplets written in Devanagari script
"""

import re
from typing import List, Tuple, Dict, Optional
from dataclasses import dataclass


@dataclass
class SyllableInfo:
    """Information about a syllable"""
    text: str
    weight: int  # 1 for short, 2 for long
    position: int


@dataclass
class BehrPattern:
    """Behr pattern information"""
    name: str
    arkaan_pattern: List[str]  # List of arkaan names
    weight_pattern: List[int]  # Full pattern as numbers (1s and 2s)
    arkaan_weights: List[List[int]]  # Pattern broken into arkaan


@dataclass
class AnalysisResult:
    """Result of behr analysis"""
    line: str
    syllables: List[str]
    weights: List[int]
    matched_behr: Optional[BehrPattern]
    closest_behr: Optional[BehrPattern]
    errors: List[Tuple[int, str]]  # (position, error_message)
    similarity_score: float


class DevanagariToISO:
    """Convert Devanagari to ISO transliteration for Urdu"""
    
    # Devanagari to ISO mapping
    VOWELS = {
        'अ': 'a', 'आ': 'ā', 'इ': 'i', 'ई': 'ī', 'उ': 'u', 'ऊ': 'ū',
        'ऋ': 'ṛ', 'ॠ': 'ṝ', 'ऌ': 'ḷ', 'ॡ': 'ḹ',
        'ए': 'e', 'ऐ': 'ai', 'ओ': 'o', 'औ': 'au'
    }
    
    CONSONANTS = {
        'क': 'k', 'ख': 'kh', 'ग': 'g', 'घ': 'gh', 'ङ': 'ṅ',
        'च': 'c', 'छ': 'ch', 'ज': 'j', 'झ': 'jh', 'ञ': 'ñ',
        'ट': 'ṭ', 'ठ': 'ṭh', 'ड': 'ḍ', 'ढ': 'ḍh', 'ण': 'ṇ',
        'त': 't', 'थ': 'th', 'द': 'd', 'ध': 'dh', 'न': 'n',
        'प': 'p', 'फ': 'ph', 'ब': 'b', 'भ': 'bh', 'म': 'm',
        'य': 'y', 'र': 'r', 'ल': 'l', 'व': 'v', 'ळ': 'ḷ',
        'श': 'ś', 'ष': 'ṣ', 'स': 's', 'ह': 'h',
        'क़': 'q', 'ख़': 'x', 'ग़': 'ġ', 'ज़': 'z', 'ड़': 'ṛ',
        'ढ़': 'ṛh', 'फ़': 'f', 'य़': 'ẏ'
    }
    
    VOWEL_MARKS = {
        'ा': 'ā', 'ि': 'i', 'ी': 'ī', 'ु': 'u', 'ू': 'ū',
        'ृ': 'ṛ', 'ॄ': 'ṝ', 'ॢ': 'ḷ', 'ॣ': 'ḹ',
        'े': 'e', 'ै': 'ai', 'ो': 'o', 'ौ': 'au', '्': ''
    }
    
    SPECIAL = {
        'ं': 'ṃ', 'ः': 'ḥ', 'ँ': '̃', 'ऽ': "'",
        '।': '.', '॥': '..'
    }
    
    @classmethod
    def convert(cls, text: str) -> str:
        """Convert Devanagari text to ISO transliteration"""
        result = []
        i = 0
        text = text.strip()
        
        while i < len(text):
            char = text[i]
            
            # Check for two-character consonants (like ख़)
            if i + 1 < len(text):
                two_char = char + text[i + 1]
                if two_char in cls.CONSONANTS:
                    # Check for vowel mark after consonant
                    if i + 2 < len(text) and text[i + 2] in cls.VOWEL_MARKS:
                        result.append(cls.CONSONANTS[two_char] + cls.VOWEL_MARKS[text[i + 2]])
                        i += 3
                        continue
                    else:
                        result.append(cls.CONSONANTS[two_char] + 'a')
                        i += 2
                        continue
            
            # Standalone vowels
            if char in cls.VOWELS:
                result.append(cls.VOWELS[char])
                i += 1
            # Consonants
            elif char in cls.CONSONANTS:
                # Check if followed by vowel mark
                if i + 1 < len(text) and text[i + 1] in cls.VOWEL_MARKS:
                    vowel_mark = cls.VOWEL_MARKS[text[i + 1]]
                    if vowel_mark:  # Not halant
                        result.append(cls.CONSONANTS[char] + vowel_mark)
                    else:  # Halant
                        result.append(cls.CONSONANTS[char])
                    i += 2
                else:
                    result.append(cls.CONSONANTS[char] + 'a')
                    i += 1
            # Special characters
            elif char in cls.SPECIAL:
                result.append(cls.SPECIAL[char])
                i += 1
            # Whitespace and punctuation
            elif char in ' \t\n.,!?;:"-':
                result.append(char)
                i += 1
            else:
                i += 1
        
        return ''.join(result)


class SyllableAnalyzer:
    """Analyze syllables and their weights in transliterated text"""
    
    # Long vowels in ISO
    LONG_VOWELS = {'ā', 'ī', 'ū', 'e', 'ai', 'o', 'au', 'ē', 'ō'}
    SHORT_VOWELS = {'a', 'i', 'u'}
    
    @classmethod
    def syllabify(cls, text: str) -> List[str]:
        """Break text into syllables"""
        # Remove extra spaces and punctuation
        text = re.sub(r'[.,!?;:\-]', '', text)
        words = text.split()
        
        all_syllables = []
        for word in words:
            syllables = cls._syllabify_word(word)
            all_syllables.extend(syllables)
        
        return all_syllables
    
    @classmethod
    def _syllabify_word(cls, word: str) -> List[str]:
        """Break a single word into syllables"""
        syllables = []
        current = ""
        i = 0
        
        while i < len(word):
            char = word[i]
            
            # Check for two-character vowels
            if i + 1 < len(word):
                two_char = char + word[i + 1]
                if two_char in cls.LONG_VOWELS:
                    current += two_char
                    i += 2
                    # Check if syllable should continue
                    if i < len(word) and word[i] not in cls.LONG_VOWELS | cls.SHORT_VOWELS:
                        if i + 1 < len(word) and word[i + 1] in cls.LONG_VOWELS | cls.SHORT_VOWELS:
                            # Consonant followed by vowel - start new syllable
                            syllables.append(current)
                            current = ""
                        else:
                            current += word[i]
                            i += 1
                    continue
            
            # Add character to current syllable
            current += char
            i += 1
            
            # Check if we should end the syllable
            if i < len(word):
                next_char = word[i]
                # If we have a vowel and next is a consonant followed by vowel
                if any(v in current for v in cls.LONG_VOWELS | cls.SHORT_VOWELS):
                    if next_char not in cls.LONG_VOWELS | cls.SHORT_VOWELS:
                        # Check if next char is start of new syllable
                        if i + 1 < len(word) and (word[i + 1] in cls.LONG_VOWELS | cls.SHORT_VOWELS or
                                                    (i + 2 < len(word) and word[i + 1:i + 3] in cls.LONG_VOWELS)):
                            syllables.append(current)
                            current = ""
        
        if current:
            syllables.append(current)
        
        return syllables
    
    @classmethod
    def calculate_weight(cls, syllable: str) -> int:
        """
        Calculate weight of a syllable
        1 = short (light)
        2 = long (heavy)
        
        Rules:
        - Long vowel = 2
        - Short vowel + consonant cluster = 2
        - Short vowel alone or + single consonant at end = 1
        - Syllable ending in consonant = 2
        """
        # Check for long vowels
        for long_v in cls.LONG_VOWELS:
            if long_v in syllable:
                return 2
        
        # Count consonants after the vowel
        vowel_found = False
        consonants_after = 0
        
        for i, char in enumerate(syllable):
            if char in cls.SHORT_VOWELS:
                vowel_found = True
            elif vowel_found and char not in cls.SHORT_VOWELS | cls.LONG_VOWELS:
                consonants_after += 1
        
        # Short vowel + consonant(s) = heavy
        if consonants_after >= 1:
            return 2
        
        # Short vowel alone = light
        return 1


class BehrDatabase:
    """Database of common Urdu Behrs"""
    
    # Arkaan (feet) definitions
    ARKAAN = {
        "fa'ūlun": [1, 2, 2],           # Behr-e-Mutaqaarib
        "fā'ilun": [2, 1, 2],           # Behr-e-Mutadaarik
        "mafā'īlun": [1, 2, 2, 2],      # Behr-e-Hazaj
        "mustaf'ilun": [2, 2, 1, 2],    # Behr-e-Rajaz
        "fā'ilātun": [2, 1, 2, 2],      # Behr-e-Ramal
        "mutafā'ilun": [1, 1, 2, 1, 2], # Behr-e-Kaamil
        "mafā'ilatun": [1, 2, 1, 1, 2], # Behr-e-Wafir
        "maf'ūlāt": [2, 2, 2, 1],       # Special arkaan
        "maf'ūlu": [2, 2, 1],           # Modified arkaan
        "fa'ūl": [1, 2],                # Modified arkaan
        "fa'lun": [2, 2],               # Modified arkaan
    }
    
    @classmethod
    def get_all_behrs(cls) -> List[BehrPattern]:
        """Get all defined Behr patterns"""
        behrs = []
        
        # Behr-e-Hazaj patterns
        # 1. Hazaj Musaddas Saalim (6 arkaan, 3 per line)
        behrs.append(BehrPattern(
            name="Behr-e-Hazaj Musaddas Saalim",
            arkaan_pattern=["mafā'īlun", "mafā'īlun", "mafā'īlun"],
            weight_pattern=[1, 2, 2, 2, 1, 2, 2, 2, 1, 2, 2, 2],
            arkaan_weights=[[1, 2, 2, 2], [1, 2, 2, 2], [1, 2, 2, 2]]
        ))
        
        # 2. Hazaj Musamman Saalim (8 arkaan, 4 per line)
        behrs.append(BehrPattern(
            name="Behr-e-Hazaj Musamman Saalim",
            arkaan_pattern=["mafā'īlun", "mafā'īlun", "mafā'īlun", "mafā'īlun"],
            weight_pattern=[1, 2, 2, 2, 1, 2, 2, 2, 1, 2, 2, 2, 1, 2, 2, 2],
            arkaan_weights=[[1, 2, 2, 2], [1, 2, 2, 2], [1, 2, 2, 2], [1, 2, 2, 2]]
        ))
        
        # 3. Hazaj Musamman Akhrab
        behrs.append(BehrPattern(
            name="Behr-e-Hazaj Musamman Akhrab",
            arkaan_pattern=["maf'ūlu", "mafā'īlun", "maf'ūlu", "mafā'īlun"],
            weight_pattern=[2, 2, 1, 1, 2, 2, 2, 2, 2, 1, 1, 2, 2, 2],
            arkaan_weights=[[2, 2, 1], [1, 2, 2, 2], [2, 2, 1], [1, 2, 2, 2]]
        ))
        
        # 4. Hazaj Musamman Akhrab Makfuuf Mahzuuf
        behrs.append(BehrPattern(
            name="Behr-e-Hazaj Musamman Akhrab Makfuuf Mahzuuf",
            arkaan_pattern=["maf'ūlu", "mafā'īlu", "mafā'īlu", "fa'ūlun"],
            weight_pattern=[2, 2, 1, 1, 2, 2, 1, 1, 2, 2, 1, 1, 2, 2],
            arkaan_weights=[[2, 2, 1], [1, 2, 2, 1], [1, 2, 2, 1], [1, 2, 2]]
        ))
        
        # 5. Hazaj Musaddas Akhrab Makfuuf Mahzuuf
        behrs.append(BehrPattern(
            name="Behr-e-Hazaj Musaddas Akhrab Makfuuf Mahzuuf",
            arkaan_pattern=["maf'ūlu", "mafā'īlu", "fa'ūlun"],
            weight_pattern=[2, 2, 1, 1, 2, 2, 1, 1, 2, 2],
            arkaan_weights=[[2, 2, 1], [1, 2, 2, 1], [1, 2, 2]]
        ))
        
        # Behr-e-Ramal patterns
        # 6. Ramal Musamman Saalim
        behrs.append(BehrPattern(
            name="Behr-e-Ramal Musamman Saalim",
            arkaan_pattern=["fā'ilātun", "fā'ilātun", "fā'ilātun", "fā'ilātun"],
            weight_pattern=[2, 1, 2, 2, 2, 1, 2, 2, 2, 1, 2, 2, 2, 1, 2, 2],
            arkaan_weights=[[2, 1, 2, 2], [2, 1, 2, 2], [2, 1, 2, 2], [2, 1, 2, 2]]
        ))
        
        # 7. Ramal Musaddas Mahzuuf
        behrs.append(BehrPattern(
            name="Behr-e-Ramal Musaddas Mahzuuf",
            arkaan_pattern=["fā'ilātun", "fā'ilātun", "fā'ilun"],
            weight_pattern=[2, 1, 2, 2, 2, 1, 2, 2, 2, 1, 2],
            arkaan_weights=[[2, 1, 2, 2], [2, 1, 2, 2], [2, 1, 2]]
        ))
        
        # Behr-e-Mutaqaarib patterns
        # 8. Mutaqaarib Musamman Saalim
        behrs.append(BehrPattern(
            name="Behr-e-Mutaqaarib Musamman Saalim",
            arkaan_pattern=["fa'ūlun", "fa'ūlun", "fa'ūlun", "fa'ūlun"],
            weight_pattern=[1, 2, 2, 1, 2, 2, 1, 2, 2, 1, 2, 2],
            arkaan_weights=[[1, 2, 2], [1, 2, 2], [1, 2, 2], [1, 2, 2]]
        ))
        
        # Behr-e-Mutadaarik patterns
        # 9. Mutadaarik Musamman Saalim
        behrs.append(BehrPattern(
            name="Behr-e-Mutadaarik Musamman Saalim",
            arkaan_pattern=["fā'ilun", "fā'ilun", "fā'ilun", "fā'ilun"],
            weight_pattern=[2, 1, 2, 2, 1, 2, 2, 1, 2, 2, 1, 2],
            arkaan_weights=[[2, 1, 2], [2, 1, 2], [2, 1, 2], [2, 1, 2]]
        ))
        
        # Behr-e-Kaamil patterns
        # 10. Kaamil Musamman Saalim
        behrs.append(BehrPattern(
            name="Behr-e-Kaamil Musamman Saalim",
            arkaan_pattern=["mutafā'ilun", "mutafā'ilun", "mutafā'ilun", "mutafā'ilun"],
            weight_pattern=[1, 1, 2, 1, 2, 1, 1, 2, 1, 2, 1, 1, 2, 1, 2, 1, 1, 2, 1, 2],
            arkaan_weights=[[1, 1, 2, 1, 2], [1, 1, 2, 1, 2], [1, 1, 2, 1, 2], [1, 1, 2, 1, 2]]
        ))
        
        # Behr-e-Rajaz patterns
        # 11. Rajaz Musamman Saalim
        behrs.append(BehrPattern(
            name="Behr-e-Rajaz Musamman Saalim",
            arkaan_pattern=["mustaf'ilun", "mustaf'ilun", "mustaf'ilun", "mustaf'ilun"],
            weight_pattern=[2, 2, 1, 2, 2, 2, 1, 2, 2, 2, 1, 2, 2, 2, 1, 2],
            arkaan_weights=[[2, 2, 1, 2], [2, 2, 1, 2], [2, 2, 1, 2], [2, 2, 1, 2]]
        ))
        
        # Behr-e-Wafir patterns
        # 12. Wafir Musamman Saalim
        behrs.append(BehrPattern(
            name="Behr-e-Wafir Musamman Saalim",
            arkaan_pattern=["mafā'ilatun", "mafā'ilatun", "mafā'ilatun", "mafā'ilatun"],
            weight_pattern=[1, 2, 1, 1, 2, 1, 2, 1, 1, 2, 1, 2, 1, 1, 2, 1, 2, 1, 1, 2],
            arkaan_weights=[[1, 2, 1, 1, 2], [1, 2, 1, 1, 2], [1, 2, 1, 1, 2], [1, 2, 1, 1, 2]]
        ))
        
        # Murakkab (Composite) Behrs
        # 13. Muzaara Musamman Akhrab
        behrs.append(BehrPattern(
            name="Behr-e-Muzaara Musamman Akhrab",
            arkaan_pattern=["maf'ūlu", "fā'ilātun", "maf'ūlu", "fā'ilātun"],
            weight_pattern=[2, 2, 1, 2, 1, 2, 2, 2, 2, 1, 2, 1, 2, 2],
            arkaan_weights=[[2, 2, 1], [2, 1, 2, 2], [2, 2, 1], [2, 1, 2, 2]]
        ))
        
        # 14. Khafif Musaddas Makhbun Mahzuf Maqtu
        behrs.append(BehrPattern(
            name="Behr-e-Khafif Musaddas Makhbun Mahzuf Maqtu",
            arkaan_pattern=["fā'ilātun", "mafā'ilun", "fa'lun"],
            weight_pattern=[2, 1, 2, 2, 1, 2, 1, 2, 2, 2],
            arkaan_weights=[[2, 1, 2, 2], [1, 2, 1, 2], [2, 2]]
        ))
        
        # 15. Ramal Murabba Mahzuf Maqbuz Saalim
        behrs.append(BehrPattern(
            name="Behr-e-Ramal Murabba Mahzuf Maqbuz Saalim",
            arkaan_pattern=["fā'ilātun", "fā'ilun"],
            weight_pattern=[2, 1, 2, 2, 2, 1, 2],
            arkaan_weights=[[2, 1, 2, 2], [2, 1, 2]]
        ))
        
        return behrs


class BehrAnalyzer:
    """Main analyzer for Behr identification"""
    
    def __init__(self):
        self.converter = DevanagariToISO()
        self.syllable_analyzer = SyllableAnalyzer()
        self.behr_db = BehrDatabase()
        self.all_behrs = self.behr_db.get_all_behrs()
    
    def analyze_line(self, devanagari_line: str) -> AnalysisResult:
        """Analyze a single line of poetry"""
        # Convert to ISO
        iso_line = self.converter.convert(devanagari_line)
        
        # Get syllables
        syllables = self.syllable_analyzer.syllabify(iso_line)
        
        # Calculate weights
        weights = [self.syllable_analyzer.calculate_weight(syl) for syl in syllables]
        
        # Find matching or closest Behr
        matched_behr = self._find_exact_match(weights)
        closest_behr = self._find_closest_match(weights)
        
        # Find errors
        errors = []
        if matched_behr is None and closest_behr:
            errors = self._identify_errors(weights, closest_behr)
        
        # Calculate similarity
        similarity = self._calculate_similarity(weights, closest_behr) if closest_behr else 0.0
        
        return AnalysisResult(
            line=devanagari_line,
            syllables=syllables,
            weights=weights,
            matched_behr=matched_behr,
            closest_behr=closest_behr,
            errors=errors,
            similarity_score=similarity
        )
    
    def analyze_couplet(self, line1: str, line2: str) -> Tuple[AnalysisResult, AnalysisResult]:
        """Analyze both lines of a couplet"""
        result1 = self.analyze_line(line1)
        result2 = self.analyze_line(line2)
        return result1, result2
    
    def _find_exact_match(self, weights: List[int]) -> Optional[BehrPattern]:
        """Find exact matching Behr"""
        for behr in self.all_behrs:
            if weights == behr.weight_pattern:
                return behr
        return None
    
    def _find_closest_match(self, weights: List[int]) -> Optional[BehrPattern]:
        """Find closest matching Behr"""
        if not weights:
            return None
        
        best_match = None
        best_score = -1
        
        for behr in self.all_behrs:
            score = self._calculate_similarity(weights, behr)
            if score > best_score:
                best_score = score
                best_match = behr
        
        return best_match if best_score > 0.5 else None
    
    def _calculate_similarity(self, weights: List[int], behr: BehrPattern) -> float:
        """Calculate similarity score between weights and behr pattern"""
        if not weights or not behr:
            return 0.0
        
        pattern = behr.weight_pattern
        min_len = min(len(weights), len(pattern))
        
        if min_len == 0:
            return 0.0
        
        matches = sum(1 for i in range(min_len) if weights[i] == pattern[i])
        
        # Penalize length difference
        len_penalty = abs(len(weights) - len(pattern)) / max(len(weights), len(pattern))
        
        similarity = (matches / max(len(weights), len(pattern))) * (1 - len_penalty * 0.5)
        
        return similarity
    
    def _identify_errors(self, weights: List[int], behr: BehrPattern) -> List[Tuple[int, str]]:
        """Identify positions where the pattern breaks"""
        errors = []
        pattern = behr.weight_pattern
        
        for i in range(min(len(weights), len(pattern))):
            if weights[i] != pattern[i]:
                errors.append((i, f"Expected {pattern[i]}, got {weights[i]}"))
        
        if len(weights) != len(pattern):
            errors.append((-1, f"Length mismatch: {len(weights)} syllables vs expected {len(pattern)}"))
        
        return errors
