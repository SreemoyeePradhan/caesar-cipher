# caesar.py - Core Caesar cipher functions

def shift_char(c, shift):
    """Shift a single character by 'shift' positions. Preserve case, ignore non-letters."""
    if not c.isalpha():
        return c
    base = ord('A') if c.isupper() else ord('a')
    return chr((ord(c) - base + shift) % 26 + base)

def caesar_encrypt(text, shift):
    """Encrypt text with Caesar cipher using given shift."""
    shift = shift % 26
    return ''.join(shift_char(ch, shift) for ch in text)

def caesar_decrypt(text, shift):
    """Decrypt Caesar cipher text by reversing shift."""
    return caesar_encrypt(text, -shift)

def brute_force_caesar(ciphertext):
    """Try all possible shifts (0–25) and return candidates as (shift, plaintext)."""
    results = []
    for s in range(26):
        pt = caesar_decrypt(ciphertext, s)
        results.append((s, pt))
    return results
