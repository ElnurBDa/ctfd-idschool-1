# Title

Aurora

# Category and Tag

crypto

## Description

The northern lights dance across the sky, but can you decode their message? `KZWEMR2VIVSFIZJSGVXVUVCCNRHEGMJVJVMFEMK2GJMXITKXIV2FUM2VPJGFOWRUJVMDAPI`

## To Prepare

- The Flag: `IDSCTF{aur0r4-l1ghts-1n-th3-sk1}`
- Apply ROT13
- Encode to Base64
- Encode to Base32
- Result: `KZWEMR2VIVSFIZJSGVXVUVCCNRHEGMJVJVMFEMK2GJMXITKXIV2FUM2VPJGFOWRUJVMDAPI`

## To Solve

Reverse the encoding steps: Base32 decode, then Base64 decode, then ROT13

## Points

100

## Hint

### 1st Hint (-10 points)

Start from the end and work backwards. What encoding methods are commonly used?

### 2nd Hint (-10 points)

The rotation is a classic cipher, named after a number.

### 3rd Hint (-65 points)

Decode order: Base32 → Base64 → ROT13

