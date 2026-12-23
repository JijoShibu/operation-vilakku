# D-2 The Akshaya Centre Log · Beginner walkthrough

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/d2-v1.0.0/D-2-akshaya-centre-log.zip).

Organizer copy. This guide gives away the answer.

## 1. Open the log

Extract the player ZIP. Open `START-HERE.html`, then open `access.log` in a text editor. The log has 4,839 lines from 1 June to 10 August 2026. The centre is open from 09:00 to 18:00 IST. Every timestamp uses `+05:30`, so you can compare hours directly. No accounts, credentials, or internet connection are needed.

Each line is one request. The two numbers after `HTTP/1.1"` are the HTTP status and response size in bytes. `200` means success and `403` means the server denied that request. The `sid=` field groups requests from the same session. The `ref=` field holds a receipt or a dash.

## 2. Find large responses

Open a terminal in the extracted folder. In Windows File Explorer, you can type `powershell` into the folder's address bar and press Enter. Run one of these options.

### Windows PowerShell

```powershell
$large = Get-Content -LiteralPath .\access.log | ForEach-Object {
  if ($_ -match 'HTTP/1\.1" (?<status>\d{3}) (?<bytes>\d+) ') {
    $size = [int]$Matches.bytes
    if ($size -ge 1000000) { [pscustomobject]@{ Bytes = $size; Line = $_ } }
  }
}
$large = $large | Sort-Object Bytes -Descending
$large | ForEach-Object { $_.Line }
```

### Linux or WSL

```sh
awk '$9 ~ /^[0-9]+$/ && $9 >= 1000000 { print $9, $0 }' access.log | sort -nr
```

Here `awk` reads the ninth space-separated field, which is response size in this log. `sort -nr` puts the biggest response first. Both commands use one million bytes as a starting cutoff. They produce three results.

| Bytes | Local time | Request |
| ---: | --- | --- |
| 4,829,112 | 3 July at 11:27:46 | Public desk reference PDF |
| 2,849,276 | 18 July at 02:14:19 | Household summary export |
| 1,619,429 | 4 August at 15:08:51 | Public renewal form bundle |

The two public downloads took place during counter hours. The household summary went out at 02:14, with client label `AK-DeskBridge/0.8` and session `S-78F2C1`.

## 3. Read the full session

On Windows run `Select-String -LiteralPath .\access.log -SimpleMatch 'sid=S-78F2C1'`. On Linux or WSL run `grep -F 'sid=S-78F2C1' access.log`. In a text editor, search for `sid=S-78F2C1` and follow the four matches in order.

| 18 July, IST | Request | Status | Response bytes |
| --- | --- | --- | ---: |
| 02:14:06 | Desk history | 200 | 1,478 |
| 02:14:11 | Household summary export | 403 | 418 |
| 02:14:19 | Household summary export | 200 | 2,849,276 |
| 02:14:29 | Desk history | 200 | 997 |

The `403` entry shows the first export attempt was denied. The later `200` on `/desk/records/export?view=household-summary` shows a successful response. A small scheduled status check and several `404` errors nearby belong to separate activity. The log records the export and its size. It does not include the response body or explain how the session obtained access.

## 4. Read the receipt and submit the flag

The successful export has `ref=ONE-SESSION-TOO-MANY`. Turn the receipt lowercase, replace the hyphens with underscores, and wrap it in `flag{...}`.

```text
flag{one_session_too_many}
```
