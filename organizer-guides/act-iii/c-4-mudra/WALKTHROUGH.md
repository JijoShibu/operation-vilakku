# C-4 Mudra beginner walkthrough

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/c4-v1.0.0/C-4-mudra.zip).

Organizer copy with the answer.

## 1. Open the challenge

Extract the [player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/c4-v1.0.0/C-4-mudra.zip). Open `START-HERE.html` and follow the link to the case note. The note ties the library to the held DP-284 rollout. It also tells you how to use the recovered label. The part before the colon goes inside `flag{…}`. The rest is a handoff ID.

You need the extracted files and a local disassembler. Python 3 is useful for the byte math. No account or credentials are required. The Linux checker is optional.

## 2. Find the check function

In Ghidra, create a local non-shared project, import `libmudra.so` as ELF and accept analysis. In **Symbol Tree → Exports**, open `check`. The library still has that one public name so the Python checker can call it. In the listing or decompiler, identify the two inputs. Under the Linux x86-64 calling convention, the first arrives in `RDI` and points to the candidate bytes. The second arrives in `RSI` and holds their count.

The following command-line route was tested on the released file. Run these commands from the extracted player folder on Linux with GNU objdump:

```sh
objdump -d -Mintel libmudra.so
objdump -s -j .rodata libmudra.so
```

On Windows, LLVM objdump from an existing LLVM install or the Android NDK gives the same evidence. In PowerShell, set `$llvm` to the relevant LLVM `bin` directory and run these from the extracted player folder:

```powershell
& "$llvm/llvm-objdump.exe" -d --x86-asm-syntax=intel libmudra.so
& "$llvm/llvm-objdump.exe" -s --section=.rodata libmudra.so
```

## 3. Read the byte transform

The instructions below use the addresses from the released library's objdump listing. A project imported into Ghidra may show a different base address.

| Part of `check` | What it tells you |
| --- | --- |
| `0x1270` to `0x1281` | Rejects a missing input pointer or any length other than `0x19` (25 bytes). |
| `0x1283` to `0x128f` | XORs the first input byte with `0x5a`, adds `0x31`, and compares the result with the first target byte, `0x68`. |
| `0x1296` | Loads the address of the target table at `0x250` in `.rodata`. |
| `0x12a9` to `0x12bf` | Updates the key by adding the previous encoded byte and `0x17`. It applies XOR and addition to the next input byte before comparing it with the next table entry. |

The compiler put the first byte check before the loop. Every byte follows the same rule. Operations on `AL` and `CL` keep only eight bits, so the results wrap at 256. In Python, `& 0xff` does the same thing.

```text
key = 0x5a
for each input byte:
    encoded = ((byte XOR key) + 0x31) & 0xff
    compare encoded with the next target byte
    key = (key + encoded + 0x17) & 0xff
```

## 4. Work backwards from the table

Start with key `0x5a`. For each target byte, subtract `0x31` first. Then XOR with the current key. To update the key, use the encoded byte from the target table.

For the first byte, `0x68 - 0x31 = 0x37`. Then `0x37 XOR 0x5a = 0x6d`, which is ASCII `m`. The next key is `(0x5a + 0x68 + 0x17) & 0xff = 0xd9`. The second target byte, `0xdd`, then decodes to `u`.

Copy the 25 bytes from `.rodata` into this Python script.

```python
target = bytes.fromhex(
    "68 dd da fd e4 c3 10 d2 f6 cc 03 e0 0f e2 ec ef b6 fa b5 f2 10 19 f8 fa 6e"
)
key = 0x5a
label = bytearray()
for encoded in target:
    label.append(((encoded - 0x31) & 0xff) ^ key)
    key = (key + encoded + 0x17) & 0xff
print(label.decode("ascii"))
```

The recovered label is `mudra_xor_unfolded:KLR-07`.

## 5. Confirm and submit

On x86-64 Linux or x86-64 WSL, run this from the extracted player folder:

```sh
python3 try_mudra.py 'mudra_xor_unfolded:KLR-07'
```

The checker prints `MATCH` and exits with code 0. It expects the whole label. The scoreboard answer uses only the marker.

- Flag **`flag{mudra_xor_unfolded}`**
- Handoff ID **`KLR-07`** for the Kalari review
