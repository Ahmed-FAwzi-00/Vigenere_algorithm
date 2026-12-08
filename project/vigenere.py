def clean_key(key):
    key = "".join(c for c in key.upper() if c.isascii() and c.isalpha())
    if not key:
        raise ValueError("Key must contain at least one letter")
    return key


def _shift(text, key, sign):
    key = clean_key(key)
    out, i = [], 0
    for ch in text:
        if ch.isascii() and ch.isalpha():
            base = 65 if ch.isupper() else 97
            k = ord(key[i % len(key)]) - 65
            out.append(chr((ord(ch) - base + sign * k) % 26 + base))
            i += 1                      # المفتاح بيتحرك على الحروف بس
        else:
            out.append(ch)              # المسافات والأرقام بتفضل زي ما هي
    return "".join(out)


def encrypt(plaintext, key):
    return _shift(plaintext, key, 1)


def decrypt(ciphertext, key):
    return _shift(ciphertext, key, -1)