import unittest

from scripts.check_docs import check_links, check_paths


class RepositoryChecks(unittest.TestCase):
    def test_colliding_files_and_directories(self):
        for names in [
            ["docs/architecture.md", "docs/ARCHITECTURE.md"],
            ["Docs/guide.md", "docs/map.svg"],
            ["café.md", "cafe\u0301.md"],
        ]:
            with self.subTest(names=names):
                self.assertEqual(len(list(check_paths(names))), 1)
        self.assertEqual(list(check_paths(["docs/a.md", "docs/b.md"])), [])

    def test_relative_links_and_image_case(self):
        text = (
            "[home](../README.md#start) [same](#intro) [web](https://example.org)\n"
            "[![pic](img/overview.svg)](img/Full%20Map.pdf)\n"
            "[outside](../../README.md)"
        )
        files = {"README.md", "docs/img/Overview.svg", "docs/img/Full Map.pdf"}
        errors = list(check_links("docs/guide.md", text, files))
        self.assertEqual(len(errors), 2)
        self.assertIn("guide.md:2:", errors[0])
        self.assertIn("guide.md:3:", errors[1])
