# E-1 The Poetry Circle, Again

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/e1-v1.0.0/E-1-poetry-circle-again.zip).

**Organizer walkthrough. Contains the solution and flag.**

## Solve it in a browser

1. Extract [the player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/e1-v1.0.0/E-1-poetry-circle-again.zip) to its own folder. Open **START-HERE.html** in a browser. Keep **verse.txt** next to it. No account, password or internet connection is needed.
2. Read the case brief and the **Lantern Verse archive card**. The note says to use the founding date and to keep only its month. The entry for the founding night is **7 Kanni 1201**, so the keyword is **KANNI**. The other dates are for a public reading and a printed collection.
3. Open **verse.txt** from the link or a plain text editor. Select and copy the entire message, including the last line with braces.
4. Return to **START-HERE.html** and open **Optional offline decoder**. Paste the text into **Ciphertext**, type `KANNI` in **Keyword**, then select **Decrypt**.
5. Look in **Decoded text**. The first line starts with “Leave the lamp burning.” Line two says the buyer is waiting for the final delivery. Line three identifies it as a sealed household meter bundle. The last line is the flag.

## Flag

```text
flag{kollavarsham_key_found}
```

## How the cipher works

Vigenère uses a different shift for each letter of a repeating keyword. Number the alphabet from A = 0 through Z = 25. For each ciphertext letter, subtract the corresponding key letter’s number. If the result is less than zero, add 26. Start with `KANNI` and repeat it across the whole message. Skip spaces, punctuation, underscores and line breaks when moving through the key.

| Cipher letter | Key letter | Calculation | Plain letter |
| --- | --- | --- | --- |
| V | K | 21 − 10 = 11 | L |
| E | A | 4 − 0 = 4 | E |
| N | N | 13 − 13 = 0 | A |
| I | N | 8 − 13 + 26 = 21 | V |
| M | I | 12 − 8 = 4 | E |

The first word decodes to **Leave**. The next key letter is **K**, even though there is a space. The complete fictional recovered text is shown below.

```text
Leave the lamp burning beside the old weighhouse.
The buyer is waiting for the final delivery.
Keep the household meter bundle sealed until the signal.
Let the next reply carry only the receipt.

flag{kollavarsham_key_found}
```

If the output looks scrambled, check that you used the month from the founding night, pasted the entire file from the first letter, selected decryption, and used standard Vigenère with the key advancing only on letters.
