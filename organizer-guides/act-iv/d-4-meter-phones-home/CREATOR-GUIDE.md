# D-4 The Meter Phones Home · Creator’s guide

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/d4-v1.0.0/D-4-meter-phones-home.zip).

The instructions describe a local rebuild. Reference scripts, templates, verifiers and run sheets named below are available in the original organizer source folder. They are not part of this documentation package. Recreate them from the described build steps or use the local sources. A locally generated archive can have a different filename or checksum from the published release. The original release remains the baseline.

Organizer copy. Keep these files with the event team.

## Build prerequisites

- **Build tools.** Python 3.10 or newer, a text editor and a browser for the offline evidence.
- **Inputs.** Use the matching source bundle and confirm that the capture and its offline view came from the same build. Confirm the input revision with the maintainer before building.
- **Expected player output.** `D-4-meter-phones-home.zip`. Extract it and open `START-HERE.html` offline. Use the [player README](../../../challenges/act-iv/d-4-meter-phones-home/README.md) for the approved release and SHA-256.

See [build dependencies](../../../docs/build-dependencies.md) for source access and verification.

## Recreate the challenge

1. Create a challenge folder with an `organizer-files` subfolder. Copy `build.py` (local reference file), `brief.html` (local reference file), and `verify.py` (local reference file) into it. Use Python 3.10 or later. The build and verifier use the Python standard library.
2. Write exhibit NZ-04 as an incident reconstruction. The only evidence is a one-hour capture from concentrator MC-17. Use the approved destination list in the brief and a distinct relay address. All IPs belong to documentation ranges and all hostnames are fictional.
3. Review `make_capture()`. It creates normal DNS lookups, time sync every two minutes, approved telemetry every 90 seconds, and district status requests with varying gaps. The background includes legitimate periodic traffic so players have a reason to use the approved destination list.
4. Review the five fictional relay transactions. They start 12 minutes apart. Each has a 576-byte Base64 request body with four made-up household records. Only the closing batch carries the flag. The custom header labels the encoding. The body is split across three consecutive TCP segments, so the full receipt is recovered from the reassembled stream.
5. The builder writes classic Ethernet PCAP from fixed byte fixtures. It computes IPv4, UDP, and TCP checksums and writes monotonically ordered packet timestamps. It works without a network interface, packet capture driver, or service. Change the scenario by editing the fixture, then update the brief, walkthrough, and verifier expectations together.
6. From the challenge folder, build and verify the release.

   ```powershell
   python ./organizer-files/build.py
   python ./organizer-files/verify.py
   ```

7. Extract the new ZIP into a fresh folder and follow the [walkthrough](WALKTHROUGH.md). Check that the approved and unexpected destinations render and that the latest unexpected stream reassembles and decodes. Try a clean rebuild with `--output ./scratch` on both commands and compare the two SHA-256 values with the local organizer run sheet.
8. Share only the ZIP. It contains `START-HERE.html` and `concentrator.pcap`. When event-platform testing is authorized, download the attachment, compare both hashes, and replay the solve. Confirm display filtering and Follow TCP Stream in Wireshark or tshark as part of the remaining checks.

## Release settings

| Setting | Draft |
| --- | --- |
| Category | Forensics |
| Difficulty | Medium |
| Target time | 30–45 minutes, to be checked in a human blind playtest |
| Score | Dynamic, 500 down to 300 |
| Hint costs | 50, 75 and 100 points |
| Flag | `flag{beacon_home_exfil_seen}` |
| Flag comparison | Case-insensitive on the event platform, as specified by the playbook |
