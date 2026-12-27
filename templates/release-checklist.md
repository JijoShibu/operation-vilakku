# Challenge release checklist

Copy this checklist for each player release. Fill in the details below. Keep private QA records with the event team.

| Field | Value |
| --- | --- |
| Challenge ID and public title | |
| Previous release and proposed tag | |
| Player ZIP filename and size in bytes | |
| SHA-256 of the approved ZIP | |
| Reviewer and test date | |
| Pull request and merge commit | |
| Release page and direct download | |

## Prepare the player copy

- [ ] Confirm the public title, act and folder against the [roadmap](../docs/release-roadmap.md). Use a fresh tag for changed ZIPs. For example, a patch to `a1-v1.0.0` could use `a1-v1.0.1` and keep the filename `A-1-sadhya-snapshot.zip`.
- [ ] Compare the build output with the approved player files. Remove test-only instructions, private notes and accidental spoilers. Check each file inside any nested archive.
- [ ] Package the player files with `START-HERE.html` at the ZIP root. Keep the upload kit, walkthrough, creator guide, scripts for building the pack and event configuration outside it.
- [ ] Extract the final ZIP into a clean folder. Disconnect from the network. Open the brief, follow every evidence link and try each control with the listed [participant tools](../docs/participant-requirements.md). Check keyboard access, zoom and narrow screens.
- [ ] Have an organizer replay the intended solution against that copy. Confirm that the walkthrough, creator guide and any private scoring entry agree with the final evidence.
- [ ] Record the exact filename, byte count and SHA-256 using the [checksum commands](../docs/organizer-setup.md). Repeat these checks if you repack the ZIP.

## Review and publish

- [ ] Prepare the player README with the versioned download URL, extraction steps and checksum. Update the [SHA-256 manifest](../checksums/SHA256SUMS), guide index, roadmap and any affected guides or requirements. For a replacement release, update the existing manifest line. Review the public diff for unrelated or private files.
- [ ] Open the pull request. Run the local checks from the [contribution guide](../CONTRIBUTING.md#run-the-repository-checks). Use the offline check until the release goes live.
- [ ] After review, create the release at the reviewed commit. Use the agreed tag and title. Include the filename, SHA-256, offline start steps and a link to the player README at that tag. Attach the standalone player ZIP and publish the release. GitHub adds its own source archives automatically.
- [ ] Run or rerun the PR checks after publication. When both checks pass, merge using **Create a merge commit**. On `main`, check the new run and the green **Verified** badge on the merge commit. Record its full commit ID.

## Verify as a player

- [ ] In a signed-out window, follow the roadmap to the release. Download the named asset. Confirm the player README and the guide index lead to the same file.
- [ ] Compare the downloaded byte count with the approved ZIP. Match all 64 SHA-256 characters against the approved ZIP, player README and release notes. Ignore letter case in the hash.
- [ ] Extract the download into a new folder. Repeat the offline opening and evidence checks. Confirm the two guide links open the right challenge.
- [ ] Record the live links and results. Give the event lead the verified version for [event rehearsal](../docs/organizer-setup.md).

If a check fails, pause distribution and tell the maintainer which check failed. Use the previous verified release where available. Correct a broken link in a follow-up PR. For changed ZIP contents, use a new version and repeat the checks.

[Contribution guide](../CONTRIBUTING.md) · [Project home](../README.md)
