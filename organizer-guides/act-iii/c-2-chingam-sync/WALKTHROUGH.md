# C-2 Chingam Sync beginner walkthrough

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/c2-v1.0.0/C-2-chingam-sync.zip).

Organizer copy. Contains the flag and journal findings.

## 1. Open the challenge

Extract the [player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/c2-v1.0.0/C-2-chingam-sync.zip). Open `START-HERE.html`, then follow **Monthly sync journal**. The brief asks you to recover the receipt marker and find the records that show it was still accepted after its planned replacement. No account or credential is needed to start.

## 2. Read the bytecode

Bytecode is a list of instructions Python saves in a `.pyc` file. You can read these instructions to see how the marker was assembled.

- **Browser route** · In the journal, scroll to **Offline bytecode listing** and expand **Open the saved listing for make_marker**. This route works from the ZIP with a browser alone.
- **Terminal route** · With CPython 3.10, use the short inspection script below to generate the same listing from `chingam_sync.pyc`. Save it as `inspect_chingam.py` in your extracted working folder. Run `python3.10 inspect_chingam.py` on Linux, `py -3.10 .\inspect_chingam.py` if the Windows launcher lists that version, or give your installed Python 3.10 executable’s full path. The script reads the provided code object and shows its instructions without running the checker.

```python
import dis
from importlib.util import MAGIC_NUMBER
import marshal
from pathlib import Path
from types import CodeType

data = Path("chingam_sync.pyc").read_bytes()
if data[:4] != MAGIC_NUMBER:
    raise SystemExit("Use CPython 3.10 or read the listing in the journal.")
module = marshal.loads(data[16:])
marker = next(part for part in module.co_consts
              if isinstance(part, CodeType) and part.co_name == "make_marker")
dis.dis(marker)
```

If a different Python version reports a bad magic number, use the browser route. If the script cannot find `chingam_sync.pyc`, open the terminal in the extracted folder before running it.

## 3. Put the marker in the right order

The first `LOAD_CONST` shows the stored list of pieces. Python starts counting at zero.

| Index | Word |
| --- | --- |
| 0 | `rotated` |
| 1 | `pyc` |
| 2 | `never` |
| 3 | `token` |

1. Read the number just before each `BINARY_SUBSCR`. This instruction selects an item by its index. The order is `1`, `3`, `2`, `0`.
2. Read the separator at the start of the `join` call. It is an underscore, so the four words form `pyc_token_never_rotated`.
3. At the end, `BINARY_ADD` joins the strings `flag`, `{`, the joined words and `}`. The complete marker is **`flag{pyc_token_never_rotated}`**. Submit that exact text as the flag.

## 4. Optionally check your answer

Run the checker with CPython 3.10 from the extracted folder. Use the full marker as its only argument. For example, on Linux run the command below. With a registered Windows interpreter, replace `python3.10` with `py -3.10`.

```bash
python3.10 chingam_sync.pyc 'flag{pyc_token_never_rotated}'
```

Expected output

```text
Receipt marker matches training fixture CHS-19.
```

If you get `Receipt marker rejected.`, check the order of the four words, the underscores and both braces. The browser solve provides the same flag without running the checker.

## 5. Explain the journal finding

1. Match the artifact to training fixture **CHS-19** in the heading and fixture card.
2. **CS-101** shows that CHS-19’s **SEAL-07** was first issued on **12 January 2025 at 09:00 IST**. **CS-204** records that the planned replacement window closed on **1 April 2026 at 00:00 IST** without a replacement.
3. **CS-314** shows a replay accepted for the same fixture and seal on **29 June 2026 at 10:40 IST**. The unchanged seal links the early issue and later acceptance to the same marker. **CS-309** is for CHS-22, and **CS-312** is an archive opening without a replay.
