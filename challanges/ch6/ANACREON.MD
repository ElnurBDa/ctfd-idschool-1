# Title

Anacreon

# Category and Tag

crypto

## Description

An ancient world with mathematical secrets. Can you solve the equation? 
`KYYWQVSVGFYESZJTIF5GE2SOONGFOODXMNDXQNCMKRJG6YKEIYZE2M3IHE`

## To Prepare

- The Flag: `IDSCTF{r3b3l-w0rld-4ff1n3d}`
- Apply Affine cipher with parameters: a=5, b=8
  - Formula: E(x) = (ax + b) mod 26
  - For each letter: convert to number (A=0, B=1, ..., Z=25), apply formula, convert back
- Encode to Base64
- Encode to Base32
- Result: `KYYWQVSVGFYESZJTIF5GE2SOONGFOODXMNDXQNCMKRJG6YKEIYZE2M3IHE`

## To Solve

Base32 decode, then Base64 decode, then Affine decrypt with a=5, b=8 (inverse: a⁻¹=21, b=8, D(x) = a⁻¹(x - b) mod 26)

## Points

125

## Hint

### 1st Hint (-10 points)

This is an Affine cipher. You need to find the inverse of the multiplication factor.

### 2nd Hint (-10 points)

The decryption formula is D(x) = a⁻¹(x - b) mod 26. For a=5, find a⁻¹ such that 5 × a⁻¹ ≡ 1 (mod 26).

### 3rd Hint (-25 points)

Decode: Base32 → Base64 → Affine decrypt (a=5, b=8, inverse a=21)

