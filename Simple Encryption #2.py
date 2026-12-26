import unittest

REGION = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789.,:;-?! '()$%&\""
REGION_LEN = len(REGION)
REGION_TO_INDEX = {ch: i for i, ch in enumerate(REGION)}

# ============================================================================
# Encryption and Decryption Functions
# ============================================================================
def encrypt(text):
    # Return the input unchanged if it is None or empty
    if text is None or text == "":
        return text

    # Validate that all characters exist in REGION
    for ch in text:
        if ch not in REGION_TO_INDEX:
            raise ValueError(f"Character '{ch}' is not in REGION")

    # Step 1: Switch the case of every second character (odd indices: 1, 3, 5, ...)
    chars = list(text)
    for i in range(1, len(chars), 2):
        chars[i] = chars[i].swapcase()
    switched = "".join(chars)

    # Step 2: Replace each character (except the first) with the difference from the previous one
    result = [switched[0]]
    for i in range(1, len(switched)):
        prev_idx = REGION_TO_INDEX[switched[i - 1]]
        curr_idx = REGION_TO_INDEX[switched[i]]
        diff = (prev_idx - curr_idx) % REGION_LEN
        result.append(REGION[diff])

    # Step 3: Mirror the first character within REGION
    first_idx = REGION_TO_INDEX[result[0]]
    result[0] = REGION[REGION_LEN - 1 - first_idx]

    return "".join(result)


###############################################################################
def decrypt(encrypted_text):
    # Return the input unchanged if it is None or empty
    if encrypted_text is None or encrypted_text == "":
        return encrypted_text

    # Validate that all characters exist in REGION
    for ch in encrypted_text:
        if ch not in REGION_TO_INDEX:
            raise ValueError(f"Character '{ch}' is not in REGION")

    # Step 1: Mirror the first character back within REGION
    first_idx = REGION_TO_INDEX[encrypted_text[0]]
    first_char = REGION[REGION_LEN - 1 - first_idx]

    # Step 2: Reconstruct the character indices before the case switch
    decoded_chars = [first_char]
    prev_idx = REGION_TO_INDEX[first_char]

    for i in range(1, len(encrypted_text)):
        diff = REGION_TO_INDEX[encrypted_text[i]]
        curr_idx = (prev_idx - diff) % REGION_LEN
        curr_char = REGION[curr_idx]
        decoded_chars.append(curr_char)
        prev_idx = curr_idx

    # Step 3: Switch the case back for every second character (odd indices: 1, 3, 5, ...)
    for i in range(1, len(decoded_chars), 2):
        decoded_chars[i] = decoded_chars[i].swapcase()

    return "".join(decoded_chars)


# ============================================================================
# Test Cases
# ============================================================================
class TestCipher(unittest.TestCase):
    def test_region_length(self):
        # Verify the region contains exactly 77 unique characters
        self.assertEqual(len(REGION), 77)
        self.assertEqual(len(set(REGION)), 77)

    def test_none_and_empty_inputs(self):
        # None and empty string should be returned unchanged
        self.assertIsNone(encrypt(None))
        self.assertIsNone(decrypt(None))
        self.assertEqual(encrypt(""), "")
        self.assertEqual(decrypt(""), "")

    def test_invalid_characters_raise_error(self):
        # Characters outside REGION must raise ValueError
        for invalid_text in ["سلام", "abc\n", "a*b", "test@mail.com", "Mix3d_Case? (Test)"]:
            with self.subTest(text=invalid_text):
                with self.assertRaises(ValueError):
                    encrypt(invalid_text)
                with self.assertRaises(ValueError):
                    decrypt(invalid_text)

    def test_single_character_mirroring(self):
        # Single-character strings should mirror back to themselves after decrypt
        for ch in ["A", "B", "z", "0", '"', "&"]:
            with self.subTest(ch=ch):
                encrypted = encrypt(ch)
                self.assertEqual(encrypted, REGION[REGION_LEN - 1 - REGION_TO_INDEX[ch]])
                self.assertEqual(decrypt(encrypted), ch)

    def test_round_trip_various_strings(self):
        # Encrypting then decrypting should recover the original text
        samples = [
            "Business",
            "Hello, World!",
            "1234567890",
            ".,:;-?! '()$%&\"",
            "Mix3d Case? (Test)",
            "a",
            "ab",
        ]
        for sample in samples:
            with self.subTest(sample=sample):
                encrypted = encrypt(sample)
                self.assertNotEqual(encrypted, sample)
                self.assertEqual(decrypt(encrypted), sample)

    def test_encryption_is_deterministic(self):
        # Repeated calls with the same input should yield identical results
        text = "DeterministicCheck"
        self.assertEqual(encrypt(text), encrypt(text))

# ============================================================================
# Run Tests
# ============================================================================
if __name__ == "__main__":
    unittest.main()