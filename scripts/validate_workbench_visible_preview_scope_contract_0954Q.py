#!/usr/bin/env python3
import argparse
import json
import py_compile
import sys
import zipfile
from pathlib import Path


STAGE_ID = "0954Q_WORKBENCH_VISIBLE_PREVIEW_SCOPE_CONTRACT"
FINAL_STATUS = "WORKBENCH_VISIBLE_PREVIEW_SCOPE_CONTRACT_PASS"
NEXT_STAGE = "0954R_WORKBENCH_VISIBLE_PREVIEW_APPLY_CONTRACT_OR_GATE"
MARKER = "ALL_0954Q_WORKBENCH_VISIBLE_PREVIEW_SCOPE_CONTRACT_CHECKS_OK"

REQUIRED_FILES = [
    "docs/foundation/workbench_visible_preview_scope_contract_0954Q.md",
    "docs/foundation/workbench_visible_preview_scope_contract_0954Q.json",
    "docs/audit/workbench_visible_preview_scope_contract_0954Q_report.md",
    "docs/audit/workbench_visible_preview_scope_contract_0954Q_result.json",
    "docs/audit/workbench_visible_preview_scope_contract_0954Q_checklist.json",
    "scripts/validate_workbench_visible_preview_scope_contract_0954Q.py",
    "docs/audit_packages/workbench_visible_preview_scope_contract_0954Q_manifest.json",
]

ZIP_PATH = "docs/audit_packages/workbench_visible_preview_scope_contract_0954Q.zip"
SEALED_ASSET = "frontend/workbench/preview_bridge_candidates/art_render_blocks_readonly_preview_candidate_0954N.json"

FALSE_FLAGS = [
    "visible_preview_apply_allowed_now",
    "runtime_import_allowed",
    "active_render_allowed",
    "provider_called",
    "memory_read",
    "memory_write",
    "feishu_read",
    "feishu_writeback",
    "formal_scoring",
    "formal_export",
    "server_deploy",
    "index_html_modified",
    "frontend_runtime_modified",
    "component_grid_behavior_changed",
    "backend_modified",
    "endpoint_created",
    "route_created",
    "visible_ui_bridge_created",
    "runtime_adapter_executed",
    "active_render_plan_created",
    "inactive_actions_made_executable",
]

FORBIDDEN_ZIP_PREFIXES = (
    "frontend/",
    "backend/",
    "provider/",
    "memory/",
    "runtime/",
    "endpoint/",
    "server/",
)


def fail(message: str) -> None:
    print(f"0954Q_VALIDATION_FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)


def read_text(root: Path, rel: str) -> str:
    path = root / rel
    if not path.exists():
        fail(f"missing required file: {rel}")
    return path.read_text(encoding="utf-8")


def load_json(root: Path, rel: str):
    path = root / rel
    if not path.exists():
        fail(f"missing required json: {rel}")
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        fail(f"invalid json {rel}: {exc}")


def assert_required_files(root: Path) -> None:
    for rel in REQUIRED_FILES:
        if not (root / rel).exists():
            fail(f"missing required file: {rel}")


def assert_py_compile(root: Path) -> None:
    try:
        py_compile.compile(str(root / "scripts/validate_workbench_visible_preview_scope_contract_0954Q.py"), doraise=True)
    except py_compile.PyCompileError as exc:
        fail(f"py_compile failed: {exc}")


def assert_md(root: Path) -> None:
    text = read_text(root, "docs/foundation/workbench_visible_preview_scope_contract_0954Q.md")
    required_terms = [
        STAGE_ID,
        "final_status: WORKBENCH_VISIBLE_PREVIEW_SCOPE_CONTRACT_PASS",
        "next_stage: 0954R_WORKBENCH_VISIBLE_PREVIEW_APPLY_CONTRACT_OR_GATE",
        "next_stage_requires_explicit_decision: true",
        "source=0954P sealed readonly candidate asset",
        f"source_asset={SEALED_ASSET}",
        "target=future workbench visible preview candidate only",
        "mode=scope_contract_only_no_visible_apply",
        "visible_preview_apply_allowed_now=false",
        "readonly_candidate_asset_locked=true",
        "runtime_import_allowed=false",
        "active_render_allowed=false",
        "provider_called=false",
        "memory_read=false",
        "memory_write=false",
        "feishu_writeback=false",
        "formal_scoring=false",
        "formal_export=false",
        "server_deploy=false",
        "index_html_modified=false",
        "frontend_runtime_modified=false",
        "component_grid_behavior_changed=false",
        "backend_modified=false",
        "endpoint_created=false",
        "visible_ui_bridge_created=false",
        "active_render_plan_created=false",
        "inactive_actions_made_executable=false",
        "manifest_minus_zip=[]",
        "zip_minus_manifest=[]",
    ]
    for term in required_terms:
        if term not in text:
            fail(f"contract md missing term: {term}")
    forbidden_phrases = [
        "This stage applies",
        "runtime import performed",
        "provider call performed",
    ]
    for phrase in forbidden_phrases:
        if phrase in text:
            fail(f"contract md contains forbidden phrase: {phrase}")


def assert_json_contracts(root: Path) -> None:
    contract = load_json(root, "docs/foundation/workbench_visible_preview_scope_contract_0954Q.json")
    result = load_json(root, "docs/audit/workbench_visible_preview_scope_contract_0954Q_result.json")
    checklist = load_json(root, "docs/audit/workbench_visible_preview_scope_contract_0954Q_checklist.json")
    manifest = load_json(root, "docs/audit_packages/workbench_visible_preview_scope_contract_0954Q_manifest.json")

    for name, payload in [
        ("contract", contract),
        ("result", result),
        ("manifest", manifest),
    ]:
        if payload.get("stage_id") != STAGE_ID:
            fail(f"{name} stage_id mismatch")
        if payload.get("final_status") != FINAL_STATUS:
            fail(f"{name} final_status mismatch")
        if payload.get("recommended_next_stage") != NEXT_STAGE:
            fail(f"{name} next stage mismatch")
        if payload.get("next_stage_requires_explicit_decision") is not True:
            fail(f"{name} next_stage_requires_explicit_decision must be true")

    if contract.get("source", {}).get("sealed_asset") != SEALED_ASSET:
        fail("contract sealed asset mismatch")
    if contract.get("source", {}).get("readonly_candidate_asset_locked") is not True:
        fail("readonly candidate asset must be locked")
    if contract.get("target", {}).get("mode") != "scope_contract_only_no_visible_apply":
        fail("target mode mismatch")
    if contract.get("target", {}).get("target_kind") != "future workbench visible preview candidate only":
        fail("target kind mismatch")
    if contract.get("target", {}).get("visible_preview_apply_allowed_now") is not False:
        fail("visible preview apply must not be allowed now")

    flags = contract.get("boundary_flags", {})
    if flags.get("scope_contract_only") is not True:
        fail("scope_contract_only must be true")
    if flags.get("readonly_candidate_asset_locked") is not True:
        fail("readonly_candidate_asset_locked must be true")
    for key in FALSE_FLAGS:
        if flags.get(key) is not False:
            fail(f"contract boundary flag must be false: {key}")
    for key in ["readonly_candidate_asset_modified", "provider_modified", "runtime_import_performed", "candidate_actions_made_executable"]:
        if flags.get(key) is not False:
            fail(f"contract extra boundary flag must be false: {key}")

    for key in FALSE_FLAGS:
        if result.get(key) is not False:
            fail(f"result flag must be false: {key}")
    if result.get("readonly_candidate_asset_locked") is not True:
        fail("result readonly_candidate_asset_locked must be true")

    checks = checklist.get("checks", [])
    if len(checks) < 6 or any(item.get("status") != "PASS" for item in checks):
        fail("checklist must contain PASS checks")

    if manifest.get("zip_entry_count") != 7:
        fail("manifest zip_entry_count must be 7")
    if manifest.get("zip_entries") != REQUIRED_FILES:
        fail("manifest zip_entries mismatch")
    if manifest.get("manifest_minus_zip") != [] or manifest.get("zip_minus_manifest") != []:
        fail("manifest zip diff fields must be empty")
    summary = manifest.get("boundary_summary", {})
    if summary.get("readonly_candidate_asset_locked") is not True:
        fail("manifest readonly candidate asset lock missing")
    for key in FALSE_FLAGS:
        if summary.get(key) is not False:
            fail(f"manifest boundary flag must be false: {key}")


def assert_report(root: Path) -> None:
    report = read_text(root, "docs/audit/workbench_visible_preview_scope_contract_0954Q_report.md")
    for term in [
        "final_status: WORKBENCH_VISIBLE_PREVIEW_SCOPE_CONTRACT_PASS",
        "boundary_status: PASS",
        "next_stage: 0954R_WORKBENCH_VISIBLE_PREVIEW_APPLY_CONTRACT_OR_GATE",
        "next_stage_requires_explicit_decision: true",
        "source=0954P sealed readonly candidate asset",
        f"source_asset={SEALED_ASSET}",
        "target=future workbench visible preview candidate only",
        "mode=scope_contract_only_no_visible_apply",
        "visible_preview_apply_allowed_now=false",
        "readonly_candidate_asset_locked=true",
        "runtime_import_allowed=false",
        "active_render_allowed=false",
        "provider_called=false",
        "memory_read=false",
        "memory_write=false",
        "index_html_modified=false",
        "frontend_runtime_modified=false",
        "component_grid_behavior_changed=false",
        "seal_chain_verified=true",
        MARKER,
    ]:
        if term not in report:
            fail(f"report missing term: {term}")


def assert_prior_evidence_if_present(root: Path) -> None:
    p_result = root / "docs/audit/art_render_block_preview_bridge_readonly_seal_0954P_result.json"
    if not p_result.exists():
        return
    evidence = load_json(root, "docs/audit/art_render_block_preview_bridge_readonly_seal_0954P_result.json")
    if evidence.get("final_status") != "ART_RENDER_BLOCK_PREVIEW_BRIDGE_READONLY_SEALED":
        fail("0954P evidence is not sealed")
    if evidence.get("seal_chain_verified") is not True:
        fail("0954P seal_chain_verified must be true")
    if evidence.get("sealed_asset") != SEALED_ASSET:
        fail("0954P sealed asset mismatch")
    for key in [
        "runtime_import_allowed",
        "active_render_allowed",
        "provider_called",
        "memory_read",
        "memory_write",
        "index_html_modified",
        "frontend_runtime_modified",
        "component_grid_behavior_changed",
        "backend_modified",
        "endpoint_created",
        "inactive_actions_made_executable",
    ]:
        if evidence.get(key) is not False:
            fail(f"0954P evidence boundary must be false: {key}")


def assert_zip(root: Path) -> None:
    zip_path = root / ZIP_PATH
    if not zip_path.exists():
        fail(f"zip missing: {ZIP_PATH}")
    with zipfile.ZipFile(zip_path, "r") as archive:
        names = archive.namelist()
    if len(names) != 7:
        fail(f"ZIP_ENTRY_COUNT expected 7, got {len(names)}")
    if any(name.startswith("/") or "\\" in name or ".." in Path(name).parts for name in names):
        fail("zip contains unclean path")
    for name in names:
        if name.lower().startswith(FORBIDDEN_ZIP_PREFIXES):
            fail(f"zip contains forbidden runtime path: {name}")
    manifest = load_json(root, "docs/audit_packages/workbench_visible_preview_scope_contract_0954Q_manifest.json")
    manifest_entries = manifest.get("zip_entries", [])
    manifest_minus_zip = sorted(set(manifest_entries) - set(names))
    zip_minus_manifest = sorted(set(names) - set(manifest_entries))
    if manifest_minus_zip:
        fail(f"manifest_minus_zip={manifest_minus_zip}")
    if zip_minus_manifest:
        fail(f"zip_minus_manifest={zip_minus_manifest}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".", help="repository or extracted package root")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    assert_required_files(root)
    assert_py_compile(root)
    assert_md(root)
    assert_json_contracts(root)
    assert_report(root)
    assert_prior_evidence_if_present(root)
    assert_zip(root)
    print(MARKER)


if __name__ == "__main__":
    main()
