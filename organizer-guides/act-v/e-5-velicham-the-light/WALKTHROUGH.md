# E-5 Velicham — The Light

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/e5-v1.0.0/E-5-velicham-the-light.zip).

**Organizer copy. Contains the closing message and flag.**

## 1. Open the offline evidence

Extract the [player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/e5-v1.0.0/E-5-velicham-the-light.zip) and open **START-HERE.html**. Open both evidence files from the links. A plain text editor also works. No other challenge, sign-in or internet connection is needed.

## 2. Find the final acknowledged delivery

In **channel-register.txt**, look for batch **LAMP-17**, event **Delivery**, status **Acknowledged**, and a time at or before **22:15 IST**. Two entries match.

| Entry | Time (IST) |
| --- | --- |
| VL-305 | 22:05 |
| **VL-308** | **22:11** |

Use the newer entry, **VL-308**. VL-309 is Pricing, VL-310 is Pending, VL-311 belongs to LAMP-18, and VL-312 is after the freeze. From VL-308, copy key label **K-31** and counter start **072**. In the case file, a key label identifies the same key each time it appears, and the counter start records where the system began.

## 3. Identify the earlier transmitted entry

Compare the two settings against entries **before 22:11 IST** in **LAMP-17**. Look for status **Sent** or **Acknowledged**.

**VL-302**, a pricing entry sent at **21:46 IST**, has both **K-31** and **072**. VL-303 has only the matching key label, and VL-304 has only the matching starting counter. VL-301 is from a different batch, VL-306 is a draft, and VL-309 is later. The pair for this handoff is **VL-308 and VL-302**.

In this fictional register, the pair shows two transmissions starting with the same key and counter. That reuse is the issue the case team is documenting.

## 4. Reassemble the closing message

In **recovered-slips.txt**, keep only slips where **Delivery ID** is **VL-308** and **Earlier ID** is **VL-302**. The three slips appear as 3, 1 and 2 in the file. Read them as 1, 2 and 3.

> Delivery confirmed. Forty thousand profiles. Nireeksha Analytics bought the household meter bundle. The bills, photos and meter readings people shared in everyday life were packaged and sold.

## 5. Build the flag

Read the receipt fragments from strips 1, 2 and 3. They are **Your life**, **was the**, and **product**. Join them with spaces, lowercase them, replace the spaces with underscores and add the flag wrapper.

```text
flag{your_life_was_the_product}
```

For the workshop or blind test, report **VL-308 / VL-302**, **Nireeksha Analytics**, **40,000 profiles**, and the ordinary records named in the closing message.
