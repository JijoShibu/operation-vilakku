# D-5 The Deleted Deal · Beginner walkthrough

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/d5-v1.0.0/D-5-deleted-deal.zip).

**Organizer copy. This page contains the answer.** No account, password, phone or internet connection is needed.

## 1. Extract the evidence

Extract [the player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/d5-v1.0.0/D-5-deleted-deal.zip) and open **START-HERE.html**. The brief gives you the batch label **NZ04-005**. Extract **chat_app_data.zip** as well. It contains **messages.db** and **messages.db-wal**. Keep them together. If you want to run a database query, first copy both files into a new folder and work there.

## 2. Check what the chat app can see

This step helps explain why the ordinary chat view looks clean. It is optional for the browser route. If you have Python 3 installed, open a terminal in the folder with your two copies and run:

```powershell
python -c "import sqlite3; db=sqlite3.connect('file:messages.db?mode=ro',uri=True); print(*db.execute('SELECT id,sent_at_ist,body FROM messages WHERE conversation_id=1 ORDER BY id'),sep='\n'); db.close()"
```

On systems that use the command **python3**, use it in place of **python**. A local SQLite viewer can run the same SELECT against the copy. In the current **Quay Returns** conversation, message **220** asks about batch NZ04-005, **230** asks for receiving details, and **234** says the details were copied. The handoff itself is missing.

## 3. Read the evidence bytes

SQLite can save changes in a separate file called a **write-ahead log**, or WAL. That file may hold several versions of the same database page. An older page can still contain a message after the live chat stops showing it.

1. Return to **START-HERE.html** and expand **Offline text reader**.
2. For comparison, choose **messages.db**, select **Read printable text**, and filter for **NZ04-005**. The active question about the closing batch appears.
3. Choose **messages.db-wal** from the extracted evidence and select **Read printable text** again.
4. In **Filter text**, enter **NZ04-005**. This shows four matches. Two repeat the earlier question about the batch. The other two name Glass Kite and give the handoff details. Those are an older copy and a surviving copy of the same deleted message.

If you prefer the terminal, the following Python command reads the delivered WAL as bytes and prints the runs that mention the batch. Run it from the folder that contains the extracted WAL:

```powershell
python -c "from pathlib import Path; import re; data=Path('messages.db-wal').read_bytes(); print(*[m.decode('ascii') for m in re.findall(rb'[\x20-\x7e]{8,}',data) if b'NZ04-005' in m],sep='\n')"
```

## 4. Confirm the handoff and submit the flag

| Evidence | Recovered detail |
| --- | --- |
| Batch and buyer | NZ04-005 for Glass Kite |
| Location | Old Saffron Quay weighhouse |
| Meeting time | 15 August 2026 at 21:10 IST |
| Price | INR 84,000 for the household meter bundle |
| Channel | Lantern Verse, an encrypted channel and the lead into Act V |

The receipt at the end of the recovered message is **`flag{deleted_row_not_gone}`**.

For this release, the message text starts at byte offsets **0x6F7** and **0x170F** in the WAL. The text reader shows slightly earlier offsets because it includes the preceding timestamp. The first copy is part of message **232**, sent by **Reed Lark** at **12:24 IST on 12 August 2026**. The second sits in the space that SQLite marked free after the deletion. The **INR 840** training-crate note is unrelated to the batch.
