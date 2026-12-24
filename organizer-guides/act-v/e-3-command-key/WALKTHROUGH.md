# E-3 The Command Key

**Organizer walkthrough. Contains the key and flag.**

## Solve it offline in a browser

1. Extract the [player ZIP](../E-3-command-key-blind-playtest.zip). Open **START-HERE.html** in a browser and keep **config.bin** in the same folder. No account, password or internet connection is needed.
2. Read the **Analyst note**. The original record starts with `[handoff]`. Its first byte is the opening bracket, written as `5B` in hexadecimal.
3. Open **Optional offline byte reader**. Under **Evidence file**, select the extracted **config.bin**. The first stored byte shown is `FC`.
4. XOR `FC` with `5B` to get the key `A7`. In an offline calculator with a Programmer mode, choose Hex, enter `FC`, choose XOR, enter `5B`, then press equals. The bit-by-bit result is also shown below.
5. Enter `A7` in **Key byte** and select **Apply XOR**. The recovered record starts with `[handoff]`. The `drop` field gives the fictional address **`ledger-drop[.]invalid`** and the `receipt` field gives the flag. The ledger label **LAMP-17** links the record to the earlier case.

| Value | Hex | Binary |
| --- | --- | --- |
| First stored byte | FC | 1111 1100 |
| Original opening bracket | 5B | 0101 1011 |
| Key | A7 | 1010 0111 |

XOR gives a 1 where the two input bits differ. Applying the same key again restores the original byte.

## Flag

```text
flag{xor_is_not_encryption}
```

## Optional Python method

Run this with Python 3 from the folder containing the extracted **config.bin**. It tries the 256 possible byte values and prints the result with the expected header.

```python
from pathlib import Path

stored = Path("config.bin").read_bytes()
for key in range(256):
    recovered = bytes(byte ^ key for byte in stored)
    if recovered.startswith(b"[handoff]\n"):
        print(f"Key: {key:02X}")
        print(recovered.decode("ascii"))
```

The [full recovered record](plaintext.txt) is available to organizers. A single repeated XOR byte has only 256 possible values. In this record, one known original byte is enough to recover it.
