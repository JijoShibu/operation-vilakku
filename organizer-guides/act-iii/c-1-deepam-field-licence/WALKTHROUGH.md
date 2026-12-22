# C-1 Deepam Field Licence beginner walkthrough

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/c1-v1.0.0/C-1-deepam-field-licence.zip).

Organizer copy. Contains the licence key and flag.

## 1. Open the case and prepare the terminal

Extract the [player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/c1-v1.0.0/C-1-deepam-field-licence.zip). Open `START-HERE.html` and read the release review slip. Keep the slip open for the final step. No username, password, or site is needed. The fictional licence key is the answer you are looking for.

Open a terminal in the extracted folder on an x86-64 Linux machine, an x86-64 Linux VM, or an x86-64 WSL distribution. The HTML files can be read from Windows. Use Linux to execute `fieldtool`.

```bash
uname -m
ls
file ./fieldtool
chmod +x ./fieldtool
```

Look for `x86_64` from `uname`, and `ELF 64-bit`, `x86-64`, and `not stripped` from `file`. An ELF is an executable format used on Linux. Here, `not stripped` means the compiled file still has names such as `check_key`. If `ls` does not list `fieldtool`, confirm the ZIP was fully extracted and open the terminal in the folder containing it. If Linux reports a permission problem after `chmod`, copy the extracted directory to your Linux home folder and try again.

## 2. Find the key format

Run the checker with no key to read its usage. Then print the readable text inside the binary.

```bash
./fieldtool
strings -a ./fieldtool
```

The format line is `DP-<district>-<4 digits>`. `strings` gives you that pattern, but you still need the exact district and number. There is no account to sign in to.

## 3. Read the check in Ghidra or objdump

### Ghidra

1. Start Ghidra. Create a **Non-Shared Project** in a local folder. Use **File → Import File…** and select `fieldtool`.
2. Keep the detected ELF format and 64-bit x86 language. Open the imported file and allow analysis with the default analyzers.
3. Expand **Functions** in the **Symbol Tree** and open `check_key`. If the Decompiler pane is hidden, open it from the **Window** menu.
4. Find the conditions that return success. Follow the reference used by the second `starts_with` call if you see a data address. The bytes there read `TVM`. The last comparison uses `0x1868`, which is a number written in hexadecimal. Ghidra may show that number in decimal already.

### Terminal route checked on the shipped binary

`objdump` translates machine instructions into readable assembly. These two commands show the check and the saved strings it refers to.

```bash
objdump -d -Mintel --disassemble=check_key ./fieldtool
objdump -s -j .rodata ./fieldtool
printf '%d\n' 0x1868
```

| In the disassembly | What it checks |
| --- | --- |
| `cmp rax,0xb` after `text_length` | The key is exactly 11 characters long. |
| First `starts_with` call, with `0x402000` | That address starts with bytes `44 50 2d`, which spell `DP-`. |
| Second `starts_with` call, with `0x402004` | That address starts with `54 56 4d`, which spell `TVM`. |
| `cmp al,0x2d` | Character 7 is a hyphen. |
| `read_decimal` followed by `cmp eax,0x1868` | The four digits must equal `6248`. The `printf` command confirms the conversion. |

The data addresses in this table describe the supplied build. With a rebuilt binary, use the addresses from its current disassembly.

## 4. Run the checker with the recovered key

Join the prefix, district, hyphen, and four digits. The recovered key is `DP-TVM-6248`. Enter it as one argument with the capitalization shown.

```bash
./fieldtool DP-TVM-6248
```

Expected output

```text
Licence accepted.
flag{TVM_district_key_ok}
```

Submit `flag{TVM_district_key_ok}`. As an optional check, run `./fieldtool DP-TVM-6249`. It should print `Licence rejected.` and no flag.

## 5. Explain the finding

The release review slip maps `TVM` to **Thiruvananthapuram**. The district test is part of this bench sample’s licence check. The slip links sample `FL-06` to package `DP-284 v3.4.1`, which the review team holds for examination.
