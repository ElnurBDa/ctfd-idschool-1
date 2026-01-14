# Title

Terminus

# Category and Tag

crypto

## Description

The end of the line, where all paths converge. Only the most skilled psychohistorians can calculate the solution. A secret message has been hidden using a substitution cipher. Analyze the frequency of letters to break the code and find the flag hidden within the text.

See `terminus_ciphertext.txt` for the encrypted message.

## To Prepare
- The Flag: `IDSCTF{s3ld0n-1s-pr0ud}`
- Append flag to the psychohistory text (see `terminus_plaintext.txt`)
- Apply random monoalphabetic substitution cipher
- Result saved in `terminus_ciphertext.txt`

## To Solve

Use frequency analysis to break the substitution cipher. Analyze letter frequencies in the ciphertext and compare them to typical English letter frequencies (E, T, A, O, I, N, S, H, R are most common). Look for common patterns like single-letter words, digrams, and trigrams. The flag is hidden within the decrypted text.

- https://www.dcode.fr/frequency-analysis

## Points

200

## Hint

### 1st Hint (-10 points)

All letters are equal, but some letters are more equal than others.

### 2nd Hint (-20 points)

Maybe `E` is the most equal one.
