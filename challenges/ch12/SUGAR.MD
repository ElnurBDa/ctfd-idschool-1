# Title

Sugar

# Category and Tag

steg

## Description

Now You See It...

See `o_O`

## To Prepare

- The Flag: `IDSCTF{cyber-insecure-steg}`
```bash
echo 'IDSCTF{cyber-insecure-steg}' > secret.txt

steghide embed -cf o_O.jpg -ef secret.txt
# o_O
```

## To Solve

```bash
steghide extract -sf o_O.jpg
# o_O
```

## Points

125

## Hint

### 1st Hint (-10 points)

Hiding in stego o_O

### 2nd Hint (-5 points)

**Steg**ing in **hide**o o_O

### 3rd Hint (-1 point)

steghide, yes you gave 1 point just to understand that you could not give this 1 point. Ehh...
o_O
