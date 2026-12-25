# E-2 The Bank SMS

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/e2-v1.0.0/E-2-bank-sms.zip).

**Organizer walkthrough. Contains the solution and flag.**

## Solve it offline

1. Extract the [player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/e2-v1.0.0/E-2-bank-sms.zip) into its own folder. Open **START-HERE.html** in a browser and open **sms_blob.txt** from the link or in a plain text editor. You need no accounts, passwords or internet connection.
2. Find the **Query fields** section at the bottom of the evidence file. Copy the long line below `track:`, from `GU2DINZU` through the final `====`. Leave out the field name and the short reference `EB-052`.
3. Open **Optional offline decoder** on the start page. Paste the line into **Encoded text**, select **Base32**, and choose **Decode one layer**. The result starts with `54474675`. It contains digits and letters from A to F in pairs, which is the sign of hex.
4. Choose **Use decoded text as input**. Select **Hex** and decode again. The result starts with `TGFudGVy`. It contains mixed-case letters and digits and is the remaining Base64 layer.
5. Choose **Use decoded text as input** again. Select **Base64** and decode. The note says to catalogue the fictional household meter bundle under **LAMP-17**. The last line contains the receipt to submit.

## Flag

```text
flag{layers_of_lazy_encoding}
```

| Pass | Decode as | Result |
| --- | --- | --- |
| 1 | Base32 | 312 hex characters |
| 2 | Hex | 156 Base64 characters |
| 3 | Base64 | Readable ledger note and receipt |

If a step fails, check that you copied the full tracking value and kept its trailing equals signs. Feed only the result from the previous pass into the next one. The decoder ignores whitespace caused by wrapping or pasting.

Encoding changes how bytes are written. Anyone who identifies the format can reverse these layers without a secret key.
