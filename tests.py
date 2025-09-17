# tests.py - Unit tests for caesar functions
import unittest
from pathlib import Path
from caesar import caesar_encrypt, caesar_decrypt

class TestCaesar(unittest.TestCase):
    def test_encrypt_decrypt(self):
        text = "Hello, World!"
        shift = 5
        cipher = caesar_encrypt(text, shift)
        self.assertEqual(caesar_decrypt(cipher, shift), text)

    def test_file_roundtrip(self):
        # write a small file and encrypt -> decrypt
        p = Path('data/temp_test.txt')
        p.write_text('Attack at dawn!', encoding='utf-8')
        cipher = caesar_encrypt(p.read_text(encoding='utf-8'), 7)
        p.write_text(cipher, encoding='utf-8')
        decrypted = caesar_decrypt(p.read_text(encoding='utf-8'), 7)
        self.assertEqual(decrypted, 'Attack at dawn!')
        p.unlink()

if __name__ == '__main__':
    unittest.main()
