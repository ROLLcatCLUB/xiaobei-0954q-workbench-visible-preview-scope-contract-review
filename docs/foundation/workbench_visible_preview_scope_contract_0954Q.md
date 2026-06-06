# 0954Q Workbench Visible Preview Scope Contract

## Stage

- stage_id: 0954Q_WORKBENCH_VISIBLE_PREVIEW_SCOPE_CONTRACT
- line_id: 0954_RENDER_LINE
- stage_type: scope_contract_only
- previous_stage: 0954P_ART_RENDER_BLOCK_PREVIEW_BRIDGE_READONLY_SEAL
- previous_status: ART_RENDER_BLOCK_PREVIEW_BRIDGE_READONLY_SEALED
- final_status: WORKBENCH_VISIBLE_PREVIEW_SCOPE_CONTRACT_PASS
- next_stage: 0954R_WORKBENCH_VISIBLE_PREVIEW_APPLY_CONTRACT_OR_GATE
- next_stage_requires_explicit_decision: true

## Purpose

0954Q defines the scope boundary for a future workbench visible preview candidate that may reference the sealed readonly preview candidate asset from 0954P.

This stage is not a visible preview implementation. It does not modify `frontend/workbench/index.html`, frontend runtime, componentGrid behavior, backend, provider, endpoint, memory, Feishu, scoring, export, deploy, or active render plans.

## Source And Target

- source=0954P sealed readonly candidate asset
- source_asset=frontend/workbench/preview_bridge_candidates/art_render_blocks_readonly_preview_candidate_0954N.json
- target=future workbench visible preview candidate only
- mode=scope_contract_only_no_visible_apply

The sealed readonly candidate asset remains locked. 0954Q does not edit it, import it into runtime, mount it into a visible UI, or convert inert actions into executable actions.

## Required Boundary Flags

- visible_preview_apply_allowed_now=false
- readonly_candidate_asset_locked=true
- runtime_import_allowed=false
- active_render_allowed=false
- provider_called=false
- memory_read=false
- memory_write=false
- feishu_read=false
- feishu_writeback=false
- formal_scoring=false
- formal_export=false
- server_deploy=false
- index_html_modified=false
- frontend_runtime_modified=false
- component_grid_behavior_changed=false
- backend_modified=false
- endpoint_created=false
- route_created=false
- visible_ui_bridge_created=false
- runtime_adapter_executed=false
- inactive_actions_made_executable=false
- active_render_plan_created=false

## Future 0954R Gate Shape

0954R may decide whether to write an apply contract or hold behind a gate. 0954Q only defines what 0954R must decide:

- whether the sealed candidate asset can be copied into a visible-preview candidate surface;
- whether any frontend file may be touched;
- whether a visual smoke should be required before apply;
- whether all actions must remain inert in the visible preview;
- whether teacher review wording is required before a visible mount.

0954Q itself grants none of those permissions.

## Forbidden Work

- No `index.html` modification.
- No frontend runtime modification.
- No componentGrid behavior change.
- No backend, provider, endpoint, memory, Feishu, scoring, export, deploy, or server change.
- No provider/runtime/adapter/server execution.
- No active render plan creation.
- No true visible UI bridge, route, import, or mount.
- No executable candidate actions.
- No modification to the sealed readonly candidate asset.

## Evidence Basis

0954Q relies on 0954P readonly seal evidence:

- seal_chain_verified=true
- 0954N readonly apply PASS
- 0954O readonly smoke PASS
- sealed_asset=frontend/workbench/preview_bridge_candidates/art_render_blocks_readonly_preview_candidate_0954N.json
- readonly_preview_candidate=true
- runtime_import_allowed=false
- active_render_allowed=false
- provider_called=false
- memory_read=false
- memory_write=false

## Acceptance Markers

- py_compile PASS
- validator no-arg PASS
- validator --root PASS
- ZIP clean paths
- manifest_minus_zip=[]
- zip_minus_manifest=[]
- final_status=WORKBENCH_VISIBLE_PREVIEW_SCOPE_CONTRACT_PASS
- next_stage=0954R_WORKBENCH_VISIBLE_PREVIEW_APPLY_CONTRACT_OR_GATE
- next_stage_requires_explicit_decision=true
