"""
High-Performance Pure-Python String Similarity and Phonetic Matching Algorithms for Identity Resolution.
Includes Levenshtein Distance, Jaro-Winkler Similarity, and Soundex Phonetic Encoding.
"""

import math
from typing import Optional, Tuple


class SimilarityAlgorithms:
    """Mathematical string similarity and phonetic comparison algorithms."""

    # -------------------------------------------------------------------------
    # 1. Levenshtein Distance & Normalized Similarity
    # -------------------------------------------------------------------------
    @staticmethod
    def levenshtein_distance(s1: str, s2: str) -> int:
        """Compute the minimum edit distance (insertions, deletions, substitutions) between s1 and s2."""
        if s1 == s2:
            return 0
        if not s1:
            return len(s2)
        if not s2:
            return len(s1)

        # Dynamic programming matrix (2-row optimization)
        v0 = list(range(len(s2) + 1))
        v1 = [0] * (len(s2) + 1)

        for i in range(len(s1)):
            v1[0] = i + 1
            for j in range(len(s2)):
                cost = 0 if s1[i] == s2[j] else 1
                v1[j + 1] = min(v1[j] + 1, v0[j + 1] + 1, v0[j] + cost)
            v0, v1 = v1, v0

        return v0[len(s2)]

    @staticmethod
    def levenshtein_similarity(s1: str, s2: str) -> float:
        """Normalized Levenshtein similarity score between 0.0 (completely distinct) and 1.0 (identical)."""
        if not s1 and not s2:
            return 1.0
        if not s1 or not s2:
            return 0.0

        dist = SimilarityAlgorithms.levenshtein_distance(s1.lower(), s2.lower())
        max_len = max(len(s1), len(s2))
        return 1.0 - (dist / max_len)

    # -------------------------------------------------------------------------
    # 2. Jaro & Jaro-Winkler Similarity
    # -------------------------------------------------------------------------
    @staticmethod
    def jaro_similarity(s1: str, s2: str) -> float:
        """Compute Jaro similarity metric between two strings."""
        if not s1 or not s2:
            return 0.0
        if s1 == s2:
            return 1.0

        len1, len2 = len(s1), len(s2)
        match_window = max(len1, len2) // 2 - 1
        if match_window < 0:
            match_window = 0

        s1_matches = [False] * len1
        s2_matches = [False] * len2

        matches = 0
        for i in range(len1):
            start = max(0, i - match_window)
            end = min(i + match_window + 1, len2)
            for j in range(start, end):
                if s2_matches[j]:
                    continue
                if s1[i] == s2[j]:
                    s1_matches[i] = True
                    s2_matches[j] = True
                    matches += 1
                    break

        if matches == 0:
            return 0.0

        transpositions = 0
        k = 0
        for i in range(len1):
            if not s1_matches[i]:
                continue
            while not s2_matches[k]:
                k += 1
            if s1[i] != s2[k]:
                transpositions += 1
            k += 1

        transpositions = transpositions // 2
        return (
            (matches / len1)
            + (matches / len2)
            + ((matches - transpositions) / matches)
        ) / 3.0

    @staticmethod
    def jaro_winkler_similarity(s1: str, s2: str, prefix_scaling: float = 0.1) -> float:
        """
        Compute Jaro-Winkler similarity, giving higher scores to strings that share common prefixes.
        Standard scaling factor is 0.1 (up to 4 characters prefix).
        """
        s1_clean = s1.strip().lower()
        s2_clean = s2.strip().lower()
        jaro_dist = SimilarityAlgorithms.jaro_similarity(s1_clean, s2_clean)

        # Common prefix length up to 4 characters
        prefix_len = 0
        for c1, c2 in zip(s1_clean[:4], s2_clean[:4]):
            if c1 == c2:
                prefix_len += 1
            else:
                break

        return jaro_dist + (prefix_len * prefix_scaling * (1.0 - jaro_dist))

    # -------------------------------------------------------------------------
    # 3. Soundex Phonetic Algorithm
    # -------------------------------------------------------------------------
    @staticmethod
    def soundex(name: str) -> str:
        """
        Compute the standard American Soundex code (Letter + 3 digits) for English name matching.
        Example: 'Smith' -> 'S530', 'Smyth' -> 'S530'
        """
        if not name:
            return "0000"

        clean_name = name.strip().upper()
        first_letter = clean_name[0]

        char_mapping = {
            "B": "1", "F": "1", "P": "1", "V": "1",
            "C": "2", "G": "2", "J": "2", "K": "2", "Q": "2", "S": "2", "X": "2", "Z": "2",
            "D": "3", "T": "3",
            "L": "4",
            "M": "5", "N": "5",
            "R": "6",
        }

        digits = [first_letter]
        prev_code = char_mapping.get(first_letter, "0")

        for c in clean_name[1:]:
            code = char_mapping.get(c, "0")
            if code != "0" and code != prev_code:
                digits.append(code)
            prev_code = code
            if len(digits) == 4:
                break

        while len(digits) < 4:
            digits.append("0")

        return "".join(digits[:4])

    @staticmethod
    def soundex_match(name1: str, name2: str) -> bool:
        """Returns True if two names produce identical Soundex phonetic codes."""
        if not name1 or not name2:
            return False
        return SimilarityAlgorithms.soundex(name1) == SimilarityAlgorithms.soundex(name2)

    # -------------------------------------------------------------------------
    # 4. N-Gram Jaccard Similarity
    # -------------------------------------------------------------------------
    @staticmethod
    def ngram_jaccard_similarity(s1: str, s2: str, n: int = 2) -> float:
        """Compute character n-gram Jaccard similarity score."""
        if not s1 and not s2:
            return 1.0
        if not s1 or not s2:
            return 0.0

        c1 = s1.lower().strip()
        c2 = s2.lower().strip()
        if c1 == c2:
            return 1.0

        if len(c1) < n or len(c2) < n:
            return 1.0 if c1 == c2 else 0.0

        ngrams1 = {c1[i : i + n] for i in range(len(c1) - n + 1)}
        ngrams2 = {c2[i : i + n] for i in range(len(c2) - n + 1)}

        intersection = len(ngrams1 & ngrams2)
        union = len(ngrams1 | ngrams2)
        return intersection / union if union > 0 else 0.0

    # -------------------------------------------------------------------------
    # 5. Composite Name Similarity
    # -------------------------------------------------------------------------
    @staticmethod
    def composite_name_similarity(name1: str, name2: str) -> float:
        """
        Calculates blended name similarity incorporating Jaro-Winkler,
        Levenshtein, and Phonetic Soundex match bonus.
        """
        if not name1 and not name2:
            return 1.0
        if not name1 or not name2:
            return 0.0

        jw = SimilarityAlgorithms.jaro_winkler_similarity(name1, name2)
        lev = SimilarityAlgorithms.levenshtein_similarity(name1, name2)
        soundex_bonus = 0.15 if SimilarityAlgorithms.soundex_match(name1, name2) else 0.0

        # Weighted blend: 50% Jaro-Winkler, 35% Levenshtein, 15% Phonetic bonus
        blended = (jw * 0.50) + (lev * 0.35) + soundex_bonus
        return min(1.0, round(blended, 4))
