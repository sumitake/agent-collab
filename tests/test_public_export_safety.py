"""Direct-runtime public export contract."""

import importlib.util
import hashlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
import zipfile


ROOT = Path(__file__).resolve().parents[1]


class PublicExportSafetyTests(unittest.TestCase):
    def test_development_only_paths_are_rejected_from_tree_and_archives(self) -> None:
        module = self._module()
        prohibited = {
            "_dev_route_evidence.py",
            "development-provenance.json",
            "development-route-evidence",
            "development-route-evidence.key",
            "manage_route_promotions.py",
        }
        for name in prohibited:
            relative = Path("nested") / name
            issue = module._path_violation(Path("/tmp") / relative, relative)
            self.assertIsNotNone(issue, name)
            self.assertEqual(issue.kind, "development_only_path")

            payload = io.BytesIO()
            with zipfile.ZipFile(payload, mode="w") as archive:
                archive.writestr(f"nested/{name}", b"bounded")
            violations = module._archive_violations(payload.getvalue(), "fixture.zip")
            self.assertTrue(
                any(
                    item.kind == "development_only_path"
                    and item.evidence.endswith(f"nested/{name}")
                    for item in violations
                ),
                (name, violations),
            )

    def test_only_metadata_reader_variable_names_are_exempt_in_the_runtime_client(self) -> None:
        module = self._module()
        client = Path("plugins/agent-collab/runtime_client.py")
        for provider in ("GOOGLE", "ANTHROPIC", "OPENAI", "XAI"):
            ordinary_name = f"{provider}_API_KEY"
            metadata_name = f"AGENT_COLLAB_MODEL_METADATA_{ordinary_name}"
            cases = (
                (client, metadata_name, False),
                (Path("another/runtime_client.py"), metadata_name, True),
                (client, ordinary_name, True),
                (client, f"{metadata_name}=synthetic-test-value", True),
            )
            for path, literal, should_flag in cases:
                with self.subTest(path=path, literal=literal):
                    source = f"binding = {literal!r}\n".encode()
                    violations = module._content_violations(
                        source, str(path), renamed_candidate=False, mask_path=path,
                    )
                    self.assertEqual(any(v.kind == "credential_material" for v in violations), should_flag)

    def test_readme_allows_only_complete_metadata_binding_bullets(self) -> None:
        module = self._module()
        readme = Path("plugins/agent-collab/README.md")
        published = (ROOT / readme).read_bytes()

        def flagged(data: bytes, path: Path = readme) -> bool:
            violations = module._content_violations(
                data, str(path), renamed_candidate=False, mask_path=path
            )
            return any(v.kind == "credential_material" for v in violations)

        self.assertFalse(flagged(published))
        for name in module.METADATA_READER_BINDINGS:
            with self.subTest(name=name):
                bullet = f"- `{name}`".encode()
                self.assertIn(bullet, published.splitlines())
                self.assertTrue(flagged(bullet, Path("other/README.md")))
                self.assertTrue(flagged(bullet + b" = synthetic-test-value"))
                self.assertTrue(flagged(f"- `{name}=synthetic-test-value`".encode()))

        unrelated_marker = module.CREDENTIAL_PATTERNS[0].encode()
        self.assertTrue(flagged(published + b"\n" + unrelated_marker + b"=synthetic-test-value"))

    def test_empty_header_template_in_runtime_entrypoints(self) -> None:
        module = self._module()
        header = module.BEARER_AUTHORIZATION.encode("ascii") + b" "
        empty = header + b"\x00"
        valued = header + b"synthetic-test-value\x00"
        for directory in module.RUNTIME_BUNDLE_RELS:
            entry = directory / module.runtime_bundle.ENTRYPOINT_NAME
            for path, data, flagged in (
                (entry, empty, False),
                (entry, valued, True),
                (entry, empty + valued, True),
                (entry, header, True),
                (directory / "other", empty, True),
                (Path("other") / entry.name, empty, True),
                (None, empty, True),
            ):
                with self.subTest(path=path, data=data):
                    findings = module._content_violations(data, "fixture", renamed_candidate=False, mask_path=path)
                    self.assertEqual(any(f.kind == "credential_material" for f in findings), flagged)

    def test_export_gate_uses_the_shared_manifest_validator(self) -> None:
        path = ROOT / "scripts" / "check-public-export-safety.py"
        spec = importlib.util.spec_from_file_location("direct_export", path)
        assert spec is not None and spec.loader is not None
        module = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = module
        spec.loader.exec_module(module)
        self.assertTrue(callable(module.runtime_client.validate_manifest_document))
        self.assertFalse(hasattr(module, "REQUIRED_RUNTIME_CONTRACTS"))

    def test_runtime_contract_scan_rejects_duplicate_key_manifest(self) -> None:
        module = self._module()
        with tempfile.TemporaryDirectory() as raw:
            root = self._root_with_duplicate_manifest(Path(raw), module)
            relative = next(
                path
                for path in module.RUNTIME_BUNDLE_RELS
                if "darwin-arm64" in path.as_posix()
            ) / "agent-collab-runtime"
            violation = module._runtime_contract_violation(root, relative, b"bytes")
            self.assertIsNotNone(violation)
            self.assertEqual(violation.kind, "unmanifested_runtime")

    def _module(self):
        path = ROOT / "scripts" / "check-public-export-safety.py"
        spec = importlib.util.spec_from_file_location("strict_direct_export", path)
        assert spec is not None and spec.loader is not None
        module = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = module
        spec.loader.exec_module(module)
        return module

    def _root_with_duplicate_manifest(self, root: Path, module) -> Path:
        from tests.test_protocol5_public_contract import wire_descriptor

        plugin = root / "plugins" / "agent-collab"
        plugin.mkdir(parents=True)
        bundle = root / next(
            path
            for path in module.RUNTIME_BUNDLE_RELS
            if "darwin-arm64" in path.as_posix()
        )
        bundle.mkdir(parents=True)
        member = bundle / "agent-collab-runtime"
        member.write_bytes(b"bytes")
        member.chmod(0o755)

        descriptor, digest = wire_descriptor()
        member_digest = hashlib.sha256(b"bytes").hexdigest()
        records = [
            {
                "architecture": "arm64",
                "install_mode": 0o500,
                "macho_type": "executable",
                "minimum_macos": "14.0",
                "path": "agent-collab-runtime",
                "role": "entrypoint",
                "sha256": member_digest,
                "signing_profile": "production_developer_id",
                "size": len(b"bytes"),
            }
        ]
        manifest = {
            "schema_version": 4,
            "protocol_version": 5,
            "contract_version": 4,
            "wire_contract": descriptor,
            "wire_contract_sha256": digest,
            "channel": "production",
            "artifacts": [
                {
                    "platform": "darwin",
                    "arch": "arm64",
                    "kind": "standalone_bundle",
                    "minimum_macos": "14.0",
                    "path": "runtime/darwin-arm64/agent-collab-runtime.bundle",
                    "entrypoint": "agent-collab-runtime",
                    "size": len(b"bytes"),
                    "sha256": module.runtime_bundle.compute_bundle_identity(records),
                    "provider_runtime_version": "4.0.0",
                    "signing": {
                        "mode": "developer_id",
                        "identity": "Developer ID Application: Test (ABCDEFGHIJ)",
                        "team_id": "ABCDEFGHIJ",
                        "require_notarization": True,
                        "hardened_runtime": True,
                        "secure_timestamp": True,
                    },
                    "files": records,
                }
            ],
        }
        encoded = json.dumps(manifest, separators=(",", ":"))
        (plugin / "runtime-manifest.json").write_text(
            '{"schema_version":4,' + encoded[1:], encoding="utf-8"
        )
        (plugin / "signing_policy.py").write_text(
            'EXPECTED_DEVELOPER_ID_TEAM = "ABCDEFGHIJ"\n', encoding="utf-8"
        )
        return root


if __name__ == "__main__":
    unittest.main()
