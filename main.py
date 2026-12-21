# v1: split tokens as bytes, test parity from the last digit byte
# (ASCII digit parity == digit parity) so odd huge integers are never
# converted; even tokens go through exact int() (up to 1000 digits).
import os
f, = os.listdir('/input')
data = open('/input/' + f, 'rb').read()
total = 0
for tok in data.split():
    if not tok[-1] & 1:
        x = int(tok)
        total += x * x
open('/output/' + f[:-2] + 'out', 'w').write(str(total) + '\n')
