# Build dependencies

Use the published player ZIPs for an event or workshop. To reproduce a pack, request the source bundle for its challenge ID and release tag from the maintainer. The player ZIP and public creator guide can describe the evidence without including the original build scripts, fonts or other inputs.

## Prepare the build machine

1. Match the operating system, working folder and tool versions to the reference build. Ask the maintainer for the versions and inputs the creator guide leaves open.
2. Set up tools in a local build environment. If the build needs Python packages, keep the approved versions available before disconnecting. Use a separate environment for projects that need a specific Python version.
3. Keep the source bundle separate from the files you plan to pack. Start with an empty output folder so an earlier build cannot add files to the new ZIP.

| Challenge or task | Dependencies to confirm |
| --- | --- |
| Local website and evidence pages | A text editor, a current browser for local HTML and JavaScript, and a ZIP tool. Confirm any generators listed in the source bundle. |
| A-1 and A-4 | Python 3 and Pillow for the reference image or evidence generators. Check the source bundle for font inputs. |
| C-1 | GCC, binutils and Python 3 on x86-64 Linux. |
| C-2 | CPython 3.10. The reference build used 3.10.11. |
| C-3 | Python 3.10 or newer, Android SDK Build-Tools 36.0.0 and Android SDK Platform 36 for the Windows reference build. |
| C-4 and C-5 | Python 3.8 or newer and Clang/LLD with x86-64 ELF support. Follow the platform instructions in the creator guide. |
| D-1 and D-3 | Python 3 with Pillow. The reference builds used Pillow 13.0.0. D-1 also needs the reference fonts. D-3 used Python 3.12. |
| D-2, D-4 and D-5 | Python 3. D-4 specifies Python 3.10 or newer. D-5 uses the standard SQLite module. |
| Repository checks | Git and Python 3.11 or newer. The checks use the Python standard library. The checksum check needs internet access to verify the published files. |

Use the matching creator guide and source bundle to confirm the requirements for a pack. For a new challenge, use the [challenge creation template](../templates/challenge-creation.md#design-the-exercise) to record the tools, inputs and expected outputs. The [participant requirements](participant-requirements.md) cover tools for playing and checking the extracted evidence.

## Verify the output

Follow the [release checklist](../templates/release-checklist.md) after building. Test the extracted files offline and confirm that the ZIP contains only the player files. Differences in fonts, tool versions or ZIP metadata can change the checksum. Compare all 64 SHA-256 characters before calling a rebuild byte-for-byte identical to a published copy.

[Organizer setup](organizer-setup.md) · [Contribution guide](../CONTRIBUTING.md)
