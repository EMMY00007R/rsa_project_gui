def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def extended_gcd(a, b):
    if a == 0:
        return b, 0, 1
    gcd_val, x1, y1 = extended_gcd(b % a, a)
    x = y1 - (b // a) * x1
    y = x1
    return gcd_val, x, y

def mod_inverse(e, phi):
    gcd_val, x, _ = extended_gcd(e, phi)
    if gcd_val != 1:
        raise Exception("No modular inverse")
    return x % phi

def generate_keys(p, q):
    n = p * q
    phi = (p - 1) * (q - 1)

    e = 3
    while gcd(e, phi) != 1:
        e += 2

    d = mod_inverse(e, phi)
    return (n, e), (n, d)

def reconstruct_private_key(n, e):
    # Factor n
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            p = i
            q = n // i
            break
    else:
        raise Exception("Factorization failed")

    phi = (p - 1) * (q - 1)
    d = mod_inverse(e, phi)

    return (n, d), p, q, phi

def encrypt(text, public_key):
    n, e = public_key
    return [pow(ord(c), e, n) for c in text]

def decrypt(cipher, private_key):
    n, d = private_key
    return ''.join(chr(pow(c, d, n)) for c in cipher)
