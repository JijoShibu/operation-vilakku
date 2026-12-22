# C-5 The Kalari Sequence beginner walkthrough

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/c5-v1.0.0/C-5-kalari-sequence.zip).

Organizer copy with the sequence and flag.

## 1. Open the two evidence files

Extract the [player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/c5-v1.0.0/C-5-kalari-sequence.zip) and read `START-HERE.html` and the preservation note. Keep `kalari` and `sequence.bin` together. The note tells you to look for a 20-character sequence made of uppercase letters and digits. You can start here without solving Mudra. No account or credentials are required.

From the extracted directory, run these commands on Linux:

```sh
objdump -d -Mintel kalari
objdump -s -j .rodata kalari
od -Ax -tx1 -v sequence.bin
```

On Windows, set `$llvm` to the `bin` folder of your existing LLVM or Android NDK installation and run:

```powershell
& "$llvm/llvm-objdump.exe" -d --x86-asm-syntax=intel kalari
& "$llvm/llvm-objdump.exe" -s --section=.rodata kalari
Format-Hex -LiteralPath sequence.bin
```

In Ghidra, import `kalari` as ELF into a non-shared project, run Auto Analyze, and use **Go To** to open `00201440`. If the loader gives the section a different base, find the call just after the file is closed, or look for the function that checks the bytes `4b 4c 52 01`. Open it in the Decompiler. The command-line route was tested on this release.

## 2. Find the interpreter

The call at `0x20135d` passes the file buffer, its length, and the candidate to `0x201440`. This function checks the four-byte header, then reads one operation at a time starting at file offset 4. This is the virtual machine. An **opcode** is a byte that selects an operation. The **operand** is the following byte that gives it an index or number. The **accumulator** is the one-byte working value.

| Opcode | Organizer mnemonic | What it does | Where to look in the released ELF |
| --- | --- | --- | --- |
| `2d` | STEP | Replace the working byte with `input[operand]`. Indices start at 0. | `0x201580` |
| `57` | TURN | XOR the working byte with `input[operand]`. XORing with the same byte again undoes it. | `0x201544` |
| `6b` | ADVANCE | Add the operand to the working byte and keep the low eight bits. | `0x20154a` |
| `91` | CIRCLE | Rotate the working byte left by the operand. Bits that fall off the left wrap around to the right. | `0x201564` |
| `c4` | HOLD | Check whether the working byte equals the operand. All 20 checks must match. | `0x201525` |
| `f2` | FINISH | End the program. This opcode has no operand. | `0x2014e7` |

## 3. Decode the first two checks by hand

Skip the header `4b 4c 52 01`. The first check is:

```text
2d 07   STEP input[7]
6b 2b   ADVANCE by 0x2b
91 03   CIRCLE left by 3
c4 fa   HOLD against 0xfa
```

Start from `0xfa`. Rotate right by 3 to get `0x5f`, then subtract `0x2b`. The result is `0x34`, which is the ASCII character `4`. Put it at input index 7, the eighth character.

The second check is:

```text
2d 0e   STEP input[14]
57 07   TURN using input[7]
6b 48   ADVANCE by 0x48
91 06   CIRCLE left by 6
c4 31   HOLD against 0x31
```

Rotate `0x31` right by 6 to get `0xc4`. Subtract `0x48` to get `0x7c`. XOR it with the known byte at index 7, `0x34`. The result is `0x48`, the letter `H`, at index 14.

## 4. Recover the rest of the sequence

Process the remaining checks in file order. For each check, rotate the target right, subtract the addition, and XOR with the already recovered input byte when there is a TURN. Use `& 0xff` after rotation and subtraction to stay within one byte. Store each result at the index named in STEP. Read the final result from indices 0 through 19.

The following Python 3 script reconstructs the sequence from the extracted player file. Run it in the same folder as `sequence.bin`.

```python
from pathlib import Path

program = Path("sequence.bin").read_bytes()
assert program[:4] == bytes.fromhex("4b 4c 52 01")
position = 4
recovered = {}
while program[position] != 0xf2:
    assert program[position] == 0x2d
    index = program[position + 1]
    position += 2
    previous = None
    if program[position] == 0x57:
        previous = program[position + 1]
        position += 2
    assert program[position] == 0x6b
    addition = program[position + 1]
    position += 2
    assert program[position] == 0x91
    rotation = program[position + 1]
    position += 2
    assert program[position] == 0xc4
    target = program[position + 1]
    position += 2
    value = ((target >> rotation) | (target << (8 - rotation))) & 0xff
    value = (value - addition) & 0xff
    if previous is not None:
        value ^= recovered[previous]
    recovered[index] = value
sequence = bytes(recovered[i] for i in range(20))
print(sequence.decode("ascii"))
```

The recovered sequence is **`TR6Q8NP4W2X7K9HM5J3C`**.

## 5. Confirm the flag

On x86-64 Linux or WSL, run this from the extracted player folder:

```sh
chmod +x kalari
./kalari 'TR6Q8NP4W2X7K9HM5J3C'
```

The first line is `MATCH | Kalari rehearsal sequence verified`. The next line is the official flag **`flag{kalari_vm_sequence_disarmed}`**.

### Read the flag without running the ELF

The success branch contains a second loop at `0x2013a0`. It reads 27 bytes at virtual address `0x2001d0`. Use the `.rodata` section address and file offset to locate the mask at file offset `0x1d0` in this release. It starts with `06 7f 05 42`. For each mask byte, XOR it with the sequence byte at index `i % 20` and with `(0x39 + 0x13 * i) & 0xff`. The result gives the flag body. You can read those 27 bytes with Python and apply the XOR operations to check the flag without executing the ELF.
