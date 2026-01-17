def _xor_bytes(data: bytes, key: bytes) -> bytes:
    return bytes(b ^ key[i % len(key)] for i, b in enumerate(data))


def _b36encode(n: int) -> str:
    """int -> base36 string"""
    if n == 0:
        return "0"
    digits = "0123456789abcdefghijklmnopqrstuvwxyz"
    out = []
    while n > 0:
        n, r = divmod(n, 36)
        out.append(digits[r])
    return "".join(reversed(out))


def _b36decode(s: str) -> int:
    """base36 string -> int"""
    return int(s, 36)


def obfuscate(text: str, key: str = "k") -> str:
    """
    XOR + base36 obfuscation.
    Output format: <len_in_base36>.<xored_bytes_as_base36>
    """
    data = text.encode("utf-8")
    xored = _xor_bytes(data, key.encode("utf-8"))

    # pack bytes -> int (big-endian)
    num = int.from_bytes(xored, "big") if xored else 0

    return f"{_b36encode(len(data))}.{_b36encode(num)}"


def deobfuscate(token: str, key: str = "k") -> str:
    """
    Reverse of obfuscate().
    """
    len_b36, num_b36 = token.split(".", 1)
    length = _b36decode(len_b36)
    num = _b36decode(num_b36)

    # recover bytes from int using stored length
    xored = num.to_bytes(length, "big") if length else b""
    data = _xor_bytes(xored, key.encode("utf-8"))
    return data.decode("utf-8")


# ---- demo ----
flag = ""
# t = obfuscate(flag, key="ctf")
t = "s.j6o0cnto64xg142sthg3jgyghozgkmp39otax4mxula"
print("obfuscated:", t)

print("deobfuscated:", deobfuscate(t, key="ctf"))

