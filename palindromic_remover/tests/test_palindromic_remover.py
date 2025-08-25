import pytest
import source.palindromic_remover as palindromic_remover

def test_no_palindromes_present():  # ABCDEFGHIJKLM 
    """
    This test ensures a string with no palindromic substrings is handlded correctly.
    """
    result = palindromic_remover.main(input_str="ABCDEFGHIJKLM")
    assert result == "ABCDEFGHIJKLM"

def test_palindromes_present(): #  POSZING
    """
    This test ensures multiple palindromes can be removed 
    "ABBAPOLEVELSSISAMAZING" has 3 palindromes, shown in brackets: (ABBA)PO(LEVEL)S(SIS)(AMA)ZING
    """
    result = palindromic_remover.main(input_str="ABBAPOLEVELSSISAMAZING")
    assert result == "POSZING"

def test_single_character_palindromes(): # A
    """
    This test case ensures that single character palindromes are not removed.
    """
    result = palindromic_remover.main(input_str="A")
    assert result == "A"   

