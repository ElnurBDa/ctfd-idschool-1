#!/usr/bin/env python3
"""
Script to generate a random substitution cipher for the Terminus challenge.
This creates a ciphertext file from the plaintext using a random monoalphabetic substitution.
"""

import random
import string

def generate_substitution_key():
    """Generate a random substitution key (monoalphabetic cipher)."""
    alphabet = string.ascii_uppercase + string.ascii_lowercase
    shuffled = list(alphabet)
    random.seed(42)  # Fixed seed for reproducibility
    random.shuffle(shuffled)
    return dict(zip(alphabet, shuffled))

def apply_substitution(text, substitution_key):
    """Apply substitution cipher to text."""
    result = []
    for char in text:
        if char in substitution_key:
            result.append(substitution_key[char])
        else:
            result.append(char)  # Keep non-alphabetic characters as-is
    return ''.join(result)

def main():
    # Read plaintext
    with open('terminus_plaintext.txt', 'r', encoding='utf-8') as f:
        plaintext = f.read()
    
    # Generate substitution key
    substitution_key = generate_substitution_key()
    
    # Apply substitution
    ciphertext = apply_substitution(plaintext, substitution_key)
    
    # Write ciphertext
    with open('terminus_ciphertext.txt', 'w', encoding='utf-8') as f:
        f.write(ciphertext)
    
    print("Substitution cipher applied successfully!")
    print(f"Plaintext length: {len(plaintext)} characters")
    print(f"Ciphertext length: {len(ciphertext)} characters")
    print("\nFirst 200 characters of ciphertext:")
    print(ciphertext[:200])

if __name__ == '__main__':
    main()

