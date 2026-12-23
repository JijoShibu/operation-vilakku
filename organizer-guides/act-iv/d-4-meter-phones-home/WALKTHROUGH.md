# D-4 The Meter Phones Home · Beginner walkthrough

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/d4-v1.0.0/D-4-meter-phones-home.zip).

Organizer copy. This guide contains the flag.

## 1. Find the unexpected destination

Extract the ZIP into an empty folder. Open `START-HERE.html` and read the approved destination list. Choose `concentrator.pcap` in **Offline capture viewer**. The viewer loads 834 packets.

| Destination | Service | Outbound starts |
| --- | --- | ---: |
| `192.0.2.53` | Approved DNS | 26 |
| `192.0.2.123` | Approved time sync | 31 |
| `198.51.100.41` | Approved telemetry | 40 |
| `198.51.100.62` | Approved district status | 24 |
| `203.0.113.79` | TCP port 80 outside the approved list | 5 |

The **Starts** column counts outbound UDP requests or new TCP connections. Time sync and telemetry also repeat. Use the approved destination list to identify routine traffic before comparing connection times.

## 2. Follow the closing stream

1. Under **Follow a TCP stream**, choose `203.0.113.79`. The five connections start at `06:45`, `18:45`, `30:45`, `42:45`, and `54:45` after the first packet. The gap is 12 minutes each time.
2. Pick **54:45**, the latest stream. The request is `POST /v2/batch` and the Host header gives `relay15.courier.example`.
3. The request was split into four TCP segments. Following the stream joins the segments in sequence. The first segment contains the HTTP headers and the next three contain pieces of the body.
4. Read `X-Payload-Encoding: base64` and `Content-Length: 576`. Expand **Server response** to see `202 Accepted`. The request body contains the evidence we need.

## 3. Decode the receipt and submit the flag

1. Click inside **Request body** and select all its text. Use Ctrl+A and Ctrl+C on Windows or Linux, or Command+A and Command+C on macOS.
2. Expand **Offline text tools**. Paste the body into **Encoded text** and click **Decode text**.
3. The result identifies batch `NZ04-005` and lists four invented household records. Earlier batches have sample receipts. The closing batch has the flag in its `receipt` field.

Submit **`flag{beacon_home_exfil_seen}`**, including braces.

## Optional Wireshark and tshark route

With Wireshark already available, open the extracted PCAP and leave network address resolution disabled. Apply this **display filter** to show only new outbound TCP connections from the concentrator to the unexpected destination.

```text
ip.src == 192.0.2.24 && ip.dst == 203.0.113.79 && tcp.flags.syn == 1 && tcp.flags.ack == 0
```

Right-click the last result and choose **Follow → TCP Stream**. Select the client-to-server direction and use ASCII display. Copy the Base64 body after the blank line. Paste it into the browser decoder from step 3. If the packet list is in relative time, the last result is 3,285 seconds from the start.

With tshark, run from the extracted folder. Use the last stream number printed by the first command in place of `N` in the second command. The `-n` option disables name resolution.

```sh
tshark -n -r concentrator.pcap -Y 'ip.src == 192.0.2.24 && ip.dst == 203.0.113.79 && tcp.flags.syn == 1 && tcp.flags.ack == 0' -T fields -e frame.time_relative -e tcp.stream
tshark -n -r concentrator.pcap -q -z "follow,tcp,ascii,N"
```

Copy only the 576-character body from the client request. The browser path and independent parser were verified locally. Wireshark and tshark replay is pending.
