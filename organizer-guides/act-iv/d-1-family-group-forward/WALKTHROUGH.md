# D-1 The Family Group Forward · Beginner walkthrough

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/d1-v1.0.0/D-1-family-group-forward.zip).

Organizer copy. This guide gives away the solution.

## 1. Open the evidence

Extract `D-1-family-group-forward-blind-playtest.zip`. Open `START-HERE.html`, then view `pooram_wishes.jpg`. It shows a Pooram greeting card with an image size of 800 × 520 pixels. The original file is 107,625 bytes. An image's size alone does not prove that another file is present.

Use the original JPEG in the extracted folder. Saving the picture again in an image editor may drop bytes that come after the visible picture. No credentials, accounts, or internet connection are needed.

## 2. Look for the second file

Open a terminal in the extracted folder. On Windows, in File Explorer, click the address bar, type `powershell`, and press Enter.

On Windows, list the file as an archive with the built-in `tar.exe`.

```powershell
tar.exe -tf .\pooram_wishes.jpg
```

You should see `ration_list.csv`. This shows that the JPEG also contains a readable archive. If you already have 7-Zip, `7z l -tzip pooram_wishes.jpg` additionally prints the archive's offset of 51,479 bytes. If you already have Binwalk, use `binwalk pooram_wishes.jpg` to look for a ZIP signature. Tool output can vary by version.

A hex editor shows what the archive tool is reading. At byte offset `0xC915`, the bytes are `FF D9 50 4B 03 04`. `FF D9` ends the JPEG. `50 4B 03 04` starts a ZIP member. The ZIP starts at `0xC917`, or 51,479 in decimal.

## 3. Recover the CSV

### Windows with built-in tools

```powershell
New-Item -ItemType Directory -Path .\carved -Force | Out-Null
tar.exe -xf .\pooram_wishes.jpg -C .\carved
Get-Content .\carved\ration_list.csv -TotalCount 4
```

If you prefer 7-Zip, run `7z x -tzip pooram_wishes.jpg -ocarved` from the same folder. If `7z` is missing from the command path, use `& 'C:\Program Files\7-Zip\7z.exe' x -tzip pooram_wishes.jpg -ocarved` in PowerShell when 7-Zip is installed there.

### Linux or WSL with unzip

```sh
mkdir -p carved
unzip pooram_wishes.jpg -d carved
head -n 4 carved/ration_list.csv
```

Info-ZIP reports 51,479 extra bytes and may return status 1 even when it recovers the file. Here those bytes are the picture. Look for `inflating: carved/ration_list.csv`, then check the file.

### Any platform with Python 3

In the evidence folder, run `python -m zipfile -e pooram_wishes.jpg carved`. Use `py -3` or `python3` in place of `python` if that is how your computer starts Python. Open `carved/ration_list.csv` in a text editor.

To carve just the ZIP from the offset you found, copy all the bytes starting at decimal offset 51,479 into a new file. Then extract that new file.

```sh
python -c "from pathlib import Path; data = Path('pooram_wishes.jpg').read_bytes(); Path('carved.zip').write_bytes(data[51479:])"
python -m zipfile -e carved.zip from-offset
```

## 4. Read the flag and explain the finding

The recovered CSV starts with comments before the column headings. The third line contains the flag.

```text
flag{ration_list_carved_out}
```

Submit the full flag, including the braces. In the fictional case, the recovered file is a sample ration register. The ordinary greeting still displayed because the archive was placed after the JPEG's end marker. The 3,456 rows use training references and demo household labels.
