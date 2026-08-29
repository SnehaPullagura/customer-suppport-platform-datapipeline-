"""
Phonetic Matching Engine for Identity Resolution.
Implements Double Metaphone, New York State Identification and Intelligence System (NYSIIS),
and Match Rating Approach (MRA) for cross-system customer name phonetic linkage.
"""

import re
from typing import List, Optional, Set, Tuple


class NYSIISPhoneticEncoder:
    """
    New York State Identification and Intelligence System (NYSIIS) Encoder.
    Transforms names into phonetic codes accounting for common Anglo-Saxon and European name variants.
    """

    @classmethod
    def encode(cls, name: str) -> str:
        if not name or not name.strip():
            return ""

        s = re.sub(r"[^A-Z]", "", name.upper().strip())
        if not s:
            return ""

        # Step 1: Initial prefix transformations
        if s.startswith("MAC"):
            s = "MCC" + s[3:]
        elif s.startswith("KN"):
            s = "N" + s[2:]
        elif s.startswith("K"):
            s = "C" + s[1:]
        elif s.startswith("PH"):
            s = "FF" + s[2:]
        elif s.startswith("PF"):
            s = "FF" + s[2:]
        elif s.startswith("SCH"):
            s = "SSS" + s[3:]

        # Step 2: Suffix transformations
        if s.endswith("EE") or s.endswith("IE"):
            s = s[:-2] + "Y"
        elif s.endswith("DT") or s.endswith("RT") or s.endswith("RD") or s.endswith("NT") or s.endswith("ND"):
            s = s[:-2] + "D"

        # Step 3: First character retention
        first_char = s[0]
        rest = s[1:]

        # Step 4: Iterative phoneme replacements
        rest = re.sub(r"EV", "AF", rest)
        rest = re.sub(r"[EIOU]", "A", rest)
        rest = re.sub(r"Q", "G", rest)
        rest = re.sub(r"Z", "S", rest)
        rest = re.sub(r"M", "N", rest)
        rest = re.sub(r"KN", "N", rest)
        rest = re.sub(r"K", "C", rest)
        rest = re.sub(r"SCH", "SSS", rest)
        rest = re.sub(r"PH", "FF", rest)
        rest = re.sub(r"SH", "S", rest)
        rest = re.sub(r"H(?=[^AEIOU])|H$", "", rest)
        rest = re.sub(r"W(?=[^AEIOU])|W$", "", rest)

        combined = first_char + rest

        # Step 5: Collapse duplicate adjacent characters
        deduped = []
        for i, char in enumerate(combined):
            if i == 0 or char != combined[i - 1]:
                deduped.append(char)

        result = "".join(deduped)

        # Step 6: Suffix clean-up
        if result.endswith("S") and len(result) > 1:
            result = result[:-1]
        if result.endswith("AY"):
            result = result[:-2] + "Y"
        if result.endswith("A") and len(result) > 1:
            result = result[:-1]

        return result[:6]


class DoubleMetaphoneEncoder:
    """
    Double Metaphone Algorithm Implementation.
    Generates Primary and Secondary phonetic keys for complex multi-lingual names.
    """

    @classmethod
    def encode(cls, name: str) -> Tuple[str, str]:
        if not name or not name.strip():
            return "", ""

        clean = re.sub(r"[^A-Z]", "", name.upper().strip())
        if not clean:
            return "", ""

        primary: List[str] = []
        secondary: List[str] = []
        length = len(clean)
        pos = 0

        # Check initial word start
        if clean.startswith("GN") or clean.startswith("KN") or clean.startswith("PN") or clean.startswith("WR") or clean.startswith("PS"):
            pos += 1

        while pos < length:
            char = clean[pos]

            if char in "AEIOUY":
                if pos == 0:
                    primary.append("A")
                    secondary.append("A")
                pos += 1
            elif char == "B":
                primary.append("P")
                secondary.append("P")
                pos += 2 if pos + 1 < length and clean[pos + 1] == "B" else 1
            elif char == "C":
                if pos + 1 < length and clean[pos + 1] == "H":
                    primary.append("X")
                    secondary.append("K")
                    pos += 2
                elif pos + 1 < length and clean[pos + 1] in "EIY":
                    primary.append("S")
                    secondary.append("S")
                    pos += 2
                else:
                    primary.append("K")
                    secondary.append("K")
                    pos += 2 if pos + 1 < length and clean[pos + 1] == "K" else 1
            elif char == "D":
                if pos + 1 < length and clean[pos + 1] == "G":
                    if pos + 2 < length and clean[pos + 2] in "IEY":
                        primary.append("J")
                        secondary.append("J")
                        pos += 3
                    else:
                        primary.append("TK")
                        secondary.append("TK")
                        pos += 2
                else:
                    primary.append("T")
                    secondary.append("T")
                    pos += 2 if pos + 1 < length and clean[pos + 1] == "D" else 1
            elif char == "F":
                primary.append("F")
                secondary.append("F")
                pos += 2 if pos + 1 < length and clean[pos + 1] == "F" else 1
            elif char == "G":
                if pos + 1 < length and clean[pos + 1] == "H":
                    if pos > 0 and clean[pos - 1] not in "AEIOUY":
                        primary.append("K")
                        secondary.append("K")
                    pos += 2
                elif pos + 1 < length and clean[pos + 1] in "EIY":
                    primary.append("J")
                    secondary.append("K")
                    pos += 2
                else:
                    primary.append("K")
                    secondary.append("K")
                    pos += 2 if pos + 1 < length and clean[pos + 1] == "G" else 1
            elif char == "H":
                if (pos == 0 or clean[pos - 1] in "AEIOUY") and pos + 1 < length and clean[pos + 1] in "AEIOUY":
                    primary.append("H")
                    secondary.append("H")
                    pos += 2
                else:
                    pos += 1
            elif char == "J":
                primary.append("J")
                secondary.append("A")
                pos += 2 if pos + 1 < length and clean[pos + 1] == "J" else 1
            elif char == "K":
                primary.append("K")
                secondary.append("K")
                pos += 2 if pos + 1 < length and clean[pos + 1] == "K" else 1
            elif char == "L":
                primary.append("L")
                secondary.append("L")
                pos += 2 if pos + 1 < length and clean[pos + 1] == "L" else 1
            elif char == "M":
                primary.append("M")
                secondary.append("M")
                pos += 2 if pos + 1 < length and clean[pos + 1] == "M" else 1
            elif char == "N":
                primary.append("N")
                secondary.append("N")
                pos += 2 if pos + 1 < length and clean[pos + 1] == "N" else 1
            elif char == "P":
                if pos + 1 < length and clean[pos + 1] == "H":
                    primary.append("F")
                    secondary.append("F")
                    pos += 2
                else:
                    primary.append("P")
                    secondary.append("P")
                    pos += 2 if pos + 1 < length and clean[pos + 1] == "P" else 1
            elif char == "Q":
                primary.append("K")
                secondary.append("K")
                pos += 2 if pos + 1 < length and clean[pos + 1] == "Q" else 1
            elif char == "R":
                primary.append("R")
                secondary.append("R")
                pos += 2 if pos + 1 < length and clean[pos + 1] == "R" else 1
            elif char == "S":
                if pos + 1 < length and clean[pos + 1] == "H":
                    primary.append("X")
                    secondary.append("X")
                    pos += 2
                else:
                    primary.append("S")
                    secondary.append("S")
                    pos += 2 if pos + 1 < length and clean[pos + 1] in "SZ" else 1
            elif char == "T":
                if pos + 1 < length and clean[pos + 1] == "H":
                    primary.append("0")  # theta sound
                    secondary.append("T")
                    pos += 2
                else:
                    primary.append("T")
                    secondary.append("T")
                    pos += 2 if pos + 1 < length and clean[pos + 1] == "T" else 1
            elif char == "V":
                primary.append("F")
                secondary.append("F")
                pos += 2 if pos + 1 < length and clean[pos + 1] == "V" else 1
            elif char == "W":
                if pos + 1 < length and clean[pos + 1] in "AEIOUY":
                    primary.append("A")
                    secondary.append("F")
                pos += 1
            elif char == "X":
                primary.append("KS")
                secondary.append("KS")
                pos += 2 if pos + 1 < length and clean[pos + 1] == "X" else 1
            elif char == "Z":
                primary.append("S")
                secondary.append("S")
                pos += 2 if pos + 1 < length and clean[pos + 1] == "Z" else 1
            else:
                pos += 1

        p_str = "".join(primary)[:4]
        s_str = "".join(secondary)[:4]
        return p_str, s_str


class MatchRatingApproachEncoder:
    """
    Western Airlines Match Rating Approach (MRA) Algorithm.
    Computes comparative name similarity ratings for identity deduplication.
    """

    @classmethod
    def encode(cls, name: str) -> str:
        if not name or not name.strip():
            return ""

        clean = re.sub(r"[^A-Z]", "", name.upper().strip())
        if not clean:
            return ""

        first = clean[0]
        # Remove all vowels except the first character
        no_vowels = first + re.sub(r"[AEIOU]", "", clean[1:])

        # Remove adjacent duplicate characters
        deduped = []
        for i, char in enumerate(no_vowels):
            if i == 0 or char != no_vowels[i - 1]:
                deduped.append(char)

        encoded = "".join(deduped)
        if len(encoded) <= 6:
            return encoded
        return encoded[:3] + encoded[-3:]

    @classmethod
    def compare(cls, name1: str, name2: str) -> Tuple[bool, int]:
        """
        Compare two names using MRA rules.
        Returns (is_match, similarity_score 0-6).
        """
        mra1 = cls.encode(name1)
        mra2 = cls.encode(name2)

        if not mra1 or not mra2:
            return False, 0

        # Absolute length difference check
        len_diff = abs(len(mra1) - len(mra2))
        if len_diff > 3:
            return False, 0

        total_len = len(mra1) + len(mra2)
        min_rating = 5 if total_len <= 4 else 4 if total_len <= 7 else 3 if total_len <= 11 else 2

        # Comparison from left to right and right to left
        s1 = list(mra1)
        s2 = list(mra2)

        # Forward match
        matches = 0
        for i in range(min(len(s1), len(s2))):
            if s1[i] == s2[i]:
                matches += 1

        is_match = matches >= min_rating
        return is_match, matches
