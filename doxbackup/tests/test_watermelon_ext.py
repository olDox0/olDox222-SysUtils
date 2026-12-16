# tests/test_watermelon_fidelity.py
from pathlib import Path

from doxbackup.core.watermelon_fidelity import (
    verify_backup_fidelity_watermelon,
)


class FakeAdapter:
    def __init__(self, files):
        self.files = files

    def list_entries(self):
        return [(rel, len(data)) for rel, data in self.files.items()]

    def extract_all(self, dest):
        dest = Path(dest).resolve()

        for rel, data in self.files.items():
            target = (dest / rel).resolve()

            # Segurança: não permite escrita fora do dest.
            try:
                if dest not in target.parents and target != dest:
                    continue
            except Exception:
                continue

            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)


def test_full_ok(tmp_path):
    source = tmp_path / "source"
    source.mkdir()

    (source / "a.txt").write_bytes(b"abc")

    adapter = FakeAdapter(
        {
            "a.txt": b"abc",
        }
    )

    result = verify_backup_fidelity_watermelon(
        backup_file="fake.dox",
        source_dir=source,
        adapter=adapter,
        mode="full",
        restore_base=tmp_path / "restore",
    )

    assert result.ok, result.to_dict()


def test_full_hash_mismatch(tmp_path):
    source = tmp_path / "source"
    source.mkdir()

    (source / "a.txt").write_bytes(b"abc")

    adapter = FakeAdapter(
        {
            "a.txt": b"abd",
        }
    )

    result = verify_backup_fidelity_watermelon(
        backup_file="fake.dox",
        source_dir=source,
        adapter=adapter,
        mode="full",
        restore_base=tmp_path / "restore",
    )

    assert not result.ok
    assert result.hash_mismatch == ["a.txt"]


def test_path_traversal_is_refused(tmp_path):
    source = tmp_path / "source"
    source.mkdir()

    (source / "a.txt").write_bytes(b"abc")

    adapter = FakeAdapter(
        {
            "a.txt": b"abc",
            "../evil.txt": b"x",
        }
    )

    result = verify_backup_fidelity_watermelon(
        backup_file="fake.dox",
        source_dir=source,
        adapter=adapter,
        mode="full",
        restore_base=tmp_path / "restore",
    )

    assert not result.ok
    assert result.path_safety_violations