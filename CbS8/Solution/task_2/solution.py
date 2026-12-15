key = 'Za1EDolzhrRdPAehiGHu82HXkPa92zpd1Ofg'
ct = bytes.fromhex('3F7307755A4336416DA27ED3CE1DE715387285E84CE3130EC0CD8F748CAA')
k = [ord(x) for x in key]

s = list(range(256))
j = 0
for i in range(256):
    j = (j + s[i] + k[i % len(k)]) % 255
    s[i], s[j] = s[j], s[i]

i = 0
j = 0
result = []
for c in ct:
    i = (i + 1) % 256
    j = (j + s[i]) % 256
    s[i], s[j] = s[j], s[i]
    gamma = s[(s[i] + s[i]) % 256]
    result.append(c ^ gamma)

print(bytes(result).decode())
