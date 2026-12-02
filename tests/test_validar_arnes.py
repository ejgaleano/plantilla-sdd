"""Tests del validador del arnés (scripts/validar_arnes.py)."""
import contextlib
import io
import json
import os
import tempfile
import unittest

from scripts.validar_arnes import main, validate

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _feature(fid, status, sdd=True, name=None):
    return {"id": fid, "name": name or f"f{fid}", "status": status, "sdd": sdd}


class TestValidate(unittest.TestCase):
    def test_pending_feature_without_spec_is_valid(self):
        data = {"features": [_feature(1, "pending")]}
        self.assertEqual(validate(data, lambda p: False), [])

    def test_spec_ready_without_spec_files_reports_each_missing_file(self):
        data = {"features": [_feature(1, "spec_ready")]}
        self.assertEqual(len(validate(data, lambda p: False)), 3)

    def test_done_with_all_spec_files_is_valid(self):
        data = {"features": [_feature(1, "done")]}
        self.assertEqual(validate(data, lambda p: True), [])

    def test_feature_without_sdd_does_not_need_spec(self):
        data = {"features": [_feature(1, "done", sdd=False)]}
        self.assertEqual(validate(data, lambda p: False), [])

    def test_invalid_status_fails(self):
        data = {"features": [_feature(1, "terminado")]}
        self.assertIn("estado inválido", validate(data, lambda p: True)[0])

    def test_more_than_one_in_progress_fails(self):
        data = {"features": [_feature(1, "in_progress"), _feature(2, "in_progress")]}
        errors = validate(data, lambda p: True)
        self.assertTrue(any("in_progress" in e for e in errors))

    def test_duplicated_id_fails(self):
        data = {"features": [_feature(1, "pending", name="a"), _feature(1, "pending", name="b")]}
        self.assertIn("id duplicado: 1", validate(data, lambda p: False))

    def test_missing_features_list_fails(self):
        self.assertEqual(len(validate({}, lambda p: True)), 1)


class TestMain(unittest.TestCase):
    def test_returns_1_when_file_is_not_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "feature_list.json")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write("{no es json")
            with contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(main(path), 1)

    def test_repository_feature_list_is_valid(self):
        with open(os.path.join(ROOT, "feature_list.json"), encoding="utf-8") as fh:
            data = json.load(fh)

        def exists(path):
            return os.path.isfile(os.path.join(ROOT, path))

        self.assertEqual(validate(data, exists), [])


if __name__ == "__main__":
    unittest.main()
