import unittest
import string
import random

# ============================================================================
# Encryption and Decryption Functions
# ============================================================================
def encrypt(text, n):
    """
    Encrypt the text by moving odd-indexed characters before even-indexed ones.
    Repeat this process n times.
    """
    # Return the text unchanged if it's empty or n is not positive
    if not text or n <= 0:
        return text
    
    # Repeat the encryption process n times
    for _ in range(n):
        odd_chars = ''
        even_chars = ''
        
        # Separate characters at odd and even indices
        for i in range(len(text)):
            if i % 2 != 0:  # Odd index
                odd_chars += text[i]
            else:           # Even index
                even_chars += text[i]
        
        # Concatenate odd-indexed characters first, then even-indexed
        text = odd_chars + even_chars
    
    return text

###############################################################################
def decrypt(text, n):
    """
    Decrypt the text by reversing the encryption process.
    Repeat this process n times.
    """
    # Return the text unchanged if it's empty or n is not positive
    if not text or n <= 0:
        return text
    
    # Repeat the decryption process n times
    for _ in range(n):
        length = len(text)
        mid = length // 2  # Number of characters in the odd-indexed part
        
        # Split the text into two parts
        odd_part = text[:mid]   # First part (originally odd-indexed characters)
        even_part = text[mid:]  # Second part (originally even-indexed characters)
        
        result = ''
        
        # Interleave characters from both parts
        for i in range(mid):
            result += even_part[i]  # First from even part
            result += odd_part[i]   # Then from odd part
        
        # If the length is odd, add the last character from the even part
        if length % 2 != 0:
            result += even_part[-1]
        
        text = result
    
    return text

# ============================================================================
# Test Cases
# ============================================================================
class TestEncrypt(unittest.TestCase):
    """Tests for the encryption function"""
    
    def test_empty_string(self):
        """Empty string should be returned unchanged"""
        self.assertEqual(encrypt("", 1), "")
        self.assertEqual(encrypt("", 5), "")
    
    def test_zero_n(self):
        """If n is zero, string should be returned unchanged"""
        self.assertEqual(encrypt("012345", 0), "012345")
    
    def test_negative_n(self):
        """If n is negative, string should be returned unchanged"""
        self.assertEqual(encrypt("012345", -1), "012345")
        self.assertEqual(encrypt("abc", -10), "abc")
    
    def test_single_character(self):
        """Single character string should be returned unchanged"""
        self.assertEqual(encrypt("a", 1), "a")
        self.assertEqual(encrypt("a", 5), "a")
    
    def test_even_length_examples(self):
        """Problem examples with even length strings"""
        self.assertEqual(encrypt("012345", 1), "135024")
        self.assertEqual(encrypt("012345", 2), "304152")
        self.assertEqual(encrypt("012345", 3), "012345")
    
    def test_odd_length_examples(self):
        """Problem examples with odd length strings"""
        self.assertEqual(encrypt("01234", 1), "13024")
        self.assertEqual(encrypt("01234", 2), "32104")
        self.assertEqual(encrypt("01234", 3), "20314")
    
    def test_two_characters(self):
        """Two character string"""
        self.assertEqual(encrypt("ab", 1), "ba")
        self.assertEqual(encrypt("ab", 2), "ab")
    
    def test_three_characters(self):
        """Three character string"""
        self.assertEqual(encrypt("abc", 1), "bac")
        self.assertEqual(encrypt("abc", 2), "cab")
        self.assertEqual(encrypt("abc", 3), "abc")


class TestDecrypt(unittest.TestCase):
    """Tests for the decryption function"""
    
    def test_empty_string(self):
        """Empty string should be returned unchanged"""
        self.assertEqual(decrypt("", 1), "")
        self.assertEqual(decrypt("", 5), "")
    
    def test_zero_n(self):
        """If n is zero, string should be returned unchanged"""
        self.assertEqual(decrypt("012345", 0), "012345")
    
    def test_negative_n(self):
        """If n is negative, string should be returned unchanged"""
        self.assertEqual(decrypt("012345", -1), "012345")
    
    def test_single_character(self):
        """Single character string should be returned unchanged"""
        self.assertEqual(decrypt("a", 1), "a")
    
    def test_even_length_examples(self):
        """Problem examples with even length (reversed)"""
        self.assertEqual(decrypt("135024", 1), "012345")
        self.assertEqual(decrypt("304152", 2), "012345")
        self.assertEqual(decrypt("012345", 3), "012345")
    
    def test_odd_length_examples(self):
        """Problem examples with odd length (reversed)"""
        self.assertEqual(decrypt("13024", 1), "01234")
        self.assertEqual(decrypt("32104", 2), "01234")
        self.assertEqual(decrypt("20314", 3), "01234")


class TestRoundTrip(unittest.TestCase):
    """Round-trip tests: decrypt(encrypt(x, n), n) should equal x"""
    
    def test_round_trip_even_length(self):
        """Round-trip test for even length strings"""
        test_cases = [
            ("012345", 1),
            ("012345", 2),
            ("012345", 3),
            ("abcdef", 5),
            ("", 10),
            ("ab", 7),
        ]
        for text, n in test_cases:
            with self.subTest(text=text, n=n):
                self.assertEqual(decrypt(encrypt(text, n), n), text)
    
    def test_round_trip_odd_length(self):
        """Round-trip test for odd length strings"""
        test_cases = [
            ("01234", 1),
            ("01234", 2),
            ("01234", 3),
            ("abcde", 5),
            ("a", 10),
            ("abc", 7),
        ]
        for text, n in test_cases:
            with self.subTest(text=text, n=n):
                self.assertEqual(decrypt(encrypt(text, n), n), text)
    
    def test_round_trip_random_strings(self):
        """Round-trip test with random strings"""
        for _ in range(50):
            length = random.randint(0, 20)
            text = ''.join(random.choices(string.ascii_letters + string.digits, k=length))
            n = random.randint(0, 10)
            
            with self.subTest(text=text, n=n):
                self.assertEqual(decrypt(encrypt(text, n), n), text)


class TestInverseRelation(unittest.TestCase):
    """Test inverse relationship: decrypt(text, n) should equal encrypt(text, -n)"""
    
    def test_inverse_relationship(self):
        """decrypt(text, n) should equal encrypt(text, -n)"""
        test_cases = [
            ("012345", 1),
            ("012345", 2),
            ("012345", 3),
            ("01234", 1),
            ("01234", 2),
            ("01234", 3),
        ]
        for text, n in test_cases:
            with self.subTest(text=text, n=n):
                self.assertEqual(decrypt(text, n), encrypt(text, -n))

# ============================================================================
# Run Tests
# ============================================================================
if __name__ == '__main__':
    unittest.main(verbosity=2)