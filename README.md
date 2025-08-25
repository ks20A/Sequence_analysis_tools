This repository contains sequence analysis tools: 
    Palindrome Remover

Palindrome Remover:
    Aim: 
    Return the input string after removing any palindromic substrings within the string.
    
    Methodology:
    The process is handled by two main functions: find_palindrome and edit_string.

    First, the find_palindrome function searches the input string for palindromic substrings. It uses a nested loop to check every possible substring and identifies the longest one, along with its starting and ending indices.
    The edit_string function then repeatedly calls find_palindrome to identify and remove the longest palindromic substring. This process continues until no more palindromes of length two or greater can be found in the string. 
    The remaining characters are then returned as the final output.

    tests: tests/test_palindromic_remover.py

 
How to Run the Code: 
    Clone the repository: git clone git@github.com:ks20A/Sequence_analysis_tools.git
    
    Set up a virtual environment and install dependencies: 
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt

    To run the Palindrome Remover tests: 
    cd palindromic_remover
    pytest tests/

    
