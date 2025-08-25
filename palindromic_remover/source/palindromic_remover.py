
"""
Task: Return the input string after removing any palindromic substrings within the string.
This means that the final output string should not contain any palindromic substrings.
Palindromic substrings should be removed from largest to smallest.
"""

def find_palindrome(str, min_length=2):

    longest_palindrome = ""
    start_index = -1
    end_index = -1

    for i in range(len(str)):
        for j in range(i + min_length, len(str) + 1):
            substring = str[i:j]
            if substring == substring[::-1] and len(substring) > len(longest_palindrome):
                longest_palindrome = substring
                start_index = i
                end_index = j

    return longest_palindrome, start_index, end_index


def edit_string(str, palindrome): 

    while len(palindrome) > 1:
        palindrome, index1, index3 = find_palindrome(str)
        str = str[:index1] + str[index3:]

    return str


def main(input_str):
    palindrome = "None"
    new_str = edit_string(input_str, palindrome)
    print(f"Final string: {new_str}")
    return new_str

if __name__ == "__main__":
    main()



