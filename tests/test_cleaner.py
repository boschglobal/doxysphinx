# =====================================================================================
#  C O P Y R I G H T
# -------------------------------------------------------------------------------------
#  Copyright (c) 2027 by Dhinesh-Fedor.
#
#  Author(s):
#  - Dhinesh-Fedor
# =====================================================================================

import pytest

from doxysphinx.process import Cleaner


@pytest.mark.parametrize("output", ["source/.build/html", "build/html"])
def test_cleanup_removes_copied_resources(tmp_path, output):
    source_dir = tmp_path / "source"
    doxygen_html = source_dir / "doxygen/html"
    output_dir = tmp_path / output
    target = output_dir / "doxygen/html"
    for directory in (doxygen_html, target):
        (directory / "search").mkdir(parents=True)
        (directory / "doxygen.css").touch()
        (directory / "search/search.js").touch()
    (target / "index.html").touch()

    Cleaner(source_dir, output_dir, parallel=False).cleanup(doxygen_html)

    # only the copied resources are removed, neither their originals nor the files sphinx wrote
    assert [f.name for f in target.rglob("*") if f.is_file()] == ["index.html"]
    assert (doxygen_html / "doxygen.css").exists()
    assert (doxygen_html / "search/search.js").exists()
