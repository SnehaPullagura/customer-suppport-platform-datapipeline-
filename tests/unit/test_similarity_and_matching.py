"""
Unit Tests for Identity Resolution Similarity Algorithms and Matching Engine.
"""

import pytest
from backend.services.identity_resolution.matching_engine import IdentityMatchingEngine
from backend.services.identity_resolution.similarity_algorithms import SimilarityAlgorithms


def test_levenshtein_distance_and_similarity():
    """Verify Levenshtein distance calculation and normalized similarity."""
    assert SimilarityAlgorithms.levenshtein_distance("kitten", "sitting") == 3
    assert SimilarityAlgorithms.levenshtein_distance("rosettacode", "raisethysword") == 8
    assert SimilarityAlgorithms.levenshtein_distance("same", "same") == 0

    assert SimilarityAlgorithms.levenshtein_similarity("Smith", "Smyth") == 0.8
    assert SimilarityAlgorithms.levenshtein_similarity("123 Main St", "123 Main St") == 1.0


def test_jaro_winkler_similarity():
    """Verify Jaro and Jaro-Winkler prefix-weighted similarities."""
    s1, s2 = "martha", "marhta"
    jw = SimilarityAlgorithms.jaro_winkler_similarity(s1, s2)
    assert jw > 0.90

    # Prefix bonus check
    assert SimilarityAlgorithms.jaro_winkler_similarity("dwayne", "duane") > 0.80


def test_soundex_phonetic_encoder():
    """Verify standard Soundex phonetic encoding across English name variants."""
    assert SimilarityAlgorithms.soundex("Robert") == "R163"
    assert SimilarityAlgorithms.soundex("Rupert") == "R163"
    assert SimilarityAlgorithms.soundex("Smith") == "S530"
    assert SimilarityAlgorithms.soundex("Smyth") == "S530"

    assert SimilarityAlgorithms.soundex_match("Robert", "Rupert") is True
    assert SimilarityAlgorithms.soundex_match("Smith", "Smyth") is True
    assert SimilarityAlgorithms.soundex_match("Smith", "Johnson") is False


def test_deterministic_exact_matching():
    """Verify exact match detection for Email, Phone, and External ID."""
    rec_a = {"email": "sarah.connor@example.com", "phone": "+1-415-555-0199"}
    rec_b = {"email": "SARAH.CONNOR@EXAMPLE.COM", "phone": "+1-415-000-0000"}

    res = IdentityMatchingEngine.evaluate_deterministic_match(rec_a, rec_b)
    assert res is not None
    assert res.is_match is True
    assert res.confidence_score == 1.0
    assert "sarah.connor@example.com" in res.explanation


def test_probabilistic_multi_signal_matching():
    """Verify multi-signal probabilistic matching with name, address, and email prefix."""
    rec_a = {
        "full_name": "Jonathan Wick",
        "street_address": "123 Continental Way",
        "email": "jwick@continental.com",
        "postal_code": "10001",
    }
    rec_b = {
        "full_name": "John Wick",
        "street_address": "123 Continental Wy",
        "email": "jwick99@continental.com",
        "postal_code": "10001",
    }

    res = IdentityMatchingEngine.evaluate_probabilistic_match(rec_a, rec_b, threshold=0.75)
    assert res.is_match is True
    assert res.confidence_score >= 0.75
    assert "name_similarity" in res.signal_breakdown
    assert "address_similarity" in res.signal_breakdown


def test_ngram_and_composite_name_similarity():
    """Verify n-gram Jaccard and multi-signal composite name similarity scoring."""
    # N-gram similarity on addresses/typos
    sim = SimilarityAlgorithms.ngram_jaccard_similarity("123 Main Street", "123 Main St", n=2)
    assert sim > 0.60
    assert SimilarityAlgorithms.ngram_jaccard_similarity("exact", "exact") == 1.0

    # Composite name similarity with phonetic bonus
    comp_score = SimilarityAlgorithms.composite_name_similarity("Robert Smith", "Rupert Smyth")
    assert comp_score >= 0.80
