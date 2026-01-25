# Title

Solaria

# Category and Tag

crypto

## Description

The solar system's brightest planet hides a secret. E**x**clusively **or** not but the secret should be found out: `jQu+%s6TX3s6fKJr9qIkr9qr%pm_0-rr:^Dq<\%>r9hkpq8U;Iq#&+XpmV)Ks2N@NkF:2sqn\knr5QR:`. And it is said that there is a **based** sum: `181`.

## To Prepare

- The Flag: `IDSCTF{s0l4r14-5h1n3s-br1ght}`
- XOR with key: `SOLARIA`
- Encode to Base32
- Encode to Base64
- XOR with key: `SOLARIA`
- Encode to Base85
- Result: `jQu+%s6TX3s6fKJr9qIkr9qr%pm_0-rr:^Dq<\%>r9hkpq8U;Iq#&+XpmV)Ks2N@NkF:2sqn\knr5QR:`

## To Solve

Base64 decode, then Base32 decode, then XOR with the key `SOLARIA` (repeating)

## Points

100

## Hint

### 1st Hint (-10 points)

The key is the name of the challenge itself.

### 2nd Hint (-20 points)

XOR is a bitwise operation. You might need to brute force or guess the key length.
