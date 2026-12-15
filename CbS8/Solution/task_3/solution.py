
from Crypto.Cipher import AES

ct = bytes.fromhex("dd95b1d1373f97307b1943a00bd9a09fc9568802187663ff93cadfedd688b644")
c1 = ct[:16]
c2 = ct[16:]

for a in range(256):
    for b in range(256):
        for c in range(256):
            key = b'Super_Secret_' + bytes([a, b, c])
            d = AES.new(key, AES.MODE_ECB).decrypt(c2)
            p2 = bytes(x ^ y for x, y in zip(d, c1))
            if all(32 <= ch < 127 for ch in p2):
                print(key, p2)
