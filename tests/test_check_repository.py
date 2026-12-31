"""Regression tests for Markdown link and anchor validation."""

from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from scripts import check_repository


class MarkdownLinksTest(unittest.TestCase):
    def setUp(self):
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        root_patch = patch.object(check_repository, "ROOT", self.root)
        root_patch.start()
        self.addCleanup(root_patch.stop)

    def write(self, path, content, tracked=True):
        file = self.root / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(content, encoding="utf-8")
        if tracked:
            subprocess.run(["git", "add", "--", path], cwd=self.root, check=True)

    def check(self):
        with redirect_stdout(StringIO()) as output:
            check_repository.check_links()
        return output.getvalue()

    def test_relative_links_and_markdown_anchors(self):
        self.write("docs/Build notes.md", """# Setup & tools

## Setup & tools

## Καφές and _tea_

<a name="custom-section"></a>

Long form heading
-----------------
""")
        self.write("docs/README.md", "# Docs index\n")
        self.write("organizer-guides/CREATOR-GUIDE.md", """# Local

[Same page](#local)
[Repeat](<../docs/Build notes.md#setup--tools-1>)
[Encoded](../docs/Build%20notes.md#%CE%BA%CE%B1%CF%86%CE%AD%CF%82-and-tea)
[Custom][anchor]
[Directory](../docs/#docs-index)
[Setext](../docs/Build%20notes.md#long-form-heading)

[anchor]: ../docs/Build%20notes.md#custom-section
""")
        self.assertIn("5 relative paths and 6 anchors checked in 3 Markdown files", self.check())

    def test_broken_paths_and_fragments_are_reported_together(self):
        self.write("draft.md", "# Draft\n", tracked=False)
        self.write("README.md", "# Overview\n[Renamed](#setup)\n[Not staged](draft.md)\n")
        self.write("organizer-guides/CREATOR-GUIDE.md", "[Wrong case](../Readme.md)\n")
        with self.assertRaises(ValueError) as error:
            self.check()
        self.assertIn("README.md:2 has a missing Markdown anchor: #setup", str(error.exception))
        self.assertIn("README.md:3 has a broken or untracked link: draft.md", str(error.exception))
        self.assertIn("organizer-guides/CREATOR-GUIDE.md:1", str(error.exception))

    def test_examples_are_ignored_and_cannot_supply_anchors(self):
        self.write("README.md", """# Real section

<!-- [Hidden](missing.md) -->

~~~md
## Example section
[Example only](missing.md)
~~~

\x60[Inline example](missing.md)\x60
[Actual link](#example-section)
""")
        with self.assertRaises(ValueError) as error:
            self.check()
        self.assertEqual("README.md:11 has a missing Markdown anchor: #example-section", str(error.exception))


if __name__ == "__main__":
    unittest.main()
