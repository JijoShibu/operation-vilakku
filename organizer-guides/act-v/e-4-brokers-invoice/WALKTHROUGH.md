# E-4 The Broker’s Invoice

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/e4-v1.0.0/E-4-brokers-invoice.zip).

**Organizer copy. Contains the answer and flag.**

## 1. Open the evidence

Extract [the player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/e4-v1.0.0/E-4-brokers-invoice.zip) and open **START-HERE.html**. Follow its two links or open the text files directly in a text editor. Everything works offline and requires no sign-in.

## 2. Write down the handoff details

The handoff note gives the batch **LAMP-17**, the **Buyer** desk, the **Cleared** status, and the archive freeze at **21:25 IST**. A run at or before that time can qualify. The small training modulus is **3233**. In this exhibit, the modulus is the number you get by multiplying the two listed primes.

## 3. Find the matching register run

Open **recovery-register.txt**. Use the handoff details to narrow the list.

| Run | What to check |
| --- | --- |
| R-44 | The batch is LAMP-18. |
| R-48 | It came from the Seller desk. |
| R-51 | Its numbers give 59 × 53 = 3127. |
| R-53 | It was Pending. |
| **R-57** | It matches all handoff details. Its numbers give **61 × 53 = 3233**. |
| R-59 | Its time, 21:28 IST, is after the archive freeze. |

Copy the **invoice reference INV-214** and **tray seal S-19** from R-57.

## 4. Identify the buyer

Open **invoice-tray.txt** and search for **INV-214**. Two entries share that reference. One has seal S-11 and one has seal S-19. Use the entry with **both INV-214 and S-19**. The tray also reuses seal S-19 on INV-211.

The matching invoice names **Nireeksha Analytics** and gives the order band as **tens of thousands of household meter profiles**.

## 5. Build the flag

Read receipt line A, **Small primes**, then line B, **big mistake**. Join them as `Small primes big mistake`, lowercase the words and replace the spaces with underscores to get `small_primes_big_mistake`. Put it inside the flag wrapper.

```text
flag{small_primes_big_mistake}
```

For the workshop or blind playtest, keep **R-57**, **INV-214 / S-19**, the buyer and the order band with the flag so the organizer can check the evidence chain.
