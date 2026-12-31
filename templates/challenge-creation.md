# Challenge creation template

Copy this page into your private project folder for each new challenge. Agree on the challenge ID and learning goal with the maintainer before you build.

## Design the exercise

| Field | What to record |
| --- | --- |
| Challenge ID, title and act | Use the same ID and folder name on the player page, guides and release. |
| Learning goal | Write one sentence about what a player should be able to explain after the exercise. |
| Player task and time target | Describe what the player should hand in and how long a first attempt should take. |
| Fictional evidence | List each input, what it shows and where it appears in the player pack. |
| Tools for players | List the supported platforms, offline viewers and any accessible alternative. |
| Build prerequisites | List the host OS and architecture, tool and package versions, required inputs, source bundle revision and working folder. |
| Expected outputs | List the player ZIP filename, entry page, evidence files and test output. |

Write a short brief that tells players what happened, what evidence they have and what answer format to use. Keep solution notes and event settings in the organizer workspace.

## Build and verify

1. Start with an empty build folder. Record which inputs come from the source bundle and which files a contributor can find in the repository. In the creator guide, explain where to run the build, what it writes and how to verify the output.
2. Draft the walkthrough against the final evidence. Ask an organizer to repeat the intended solution and check that the worksheet or scoreboard accepts the expected answer. Keep the private event register in organizer storage.
3. Package the brief and evidence with `START-HERE.html` at the ZIP root. Use the [release checklist](release-checklist.md#prepare-the-player-copy) to check ZIP contents, offline links, keyboard access, zoom and the approved checksum.
4. Prepare the player README and the approved public teaching guides. Follow the [contribution guide](../CONTRIBUTING.md#choose-the-right-place) for their paths. Review the public diff and ZIP contents before release.
5. Follow the [publication steps](release-checklist.md#review-and-publish) to update the roadmap, guide index and checksum manifest. Record the release tag, public ZIP SHA-256 and review links with the build notes.

[Build dependencies](../docs/build-dependencies.md) · [Contribution guide](../CONTRIBUTING.md)
