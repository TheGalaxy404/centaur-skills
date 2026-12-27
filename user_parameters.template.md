# Local User Parameters (`user_parameters.template.md`)

Copy this file to `user_parameters.md` (gitignored) or run `/setup` via `skill-setup` to fill in your
own workstation paths, hardware ceilings, and role labels. NEVER commit `user_parameters.md` or any
personal identifiers to a public repository.

## Block 1 -- Topology & Sync Paths
- `PRIMARY_NODE`: `Desktop-Agent`
- `SECONDARY_NODE`: `Laptop-Agent`
- `MOBILE_NODE`: `Mobile-Chat`
- `SPECIALIST_NODE`: `Reasoning-Node`
- `BRIDGE_ROOT`: `./bridge`
- `COLD_BACKUP_DIR`: `./backup/bridge`
- `SCRATCH_DIR`: `./scratch/temp`
- `PRIVATE_WORK_DIR`: `./private_local_only`
- `RETURN_DOC_NAME`: `Gemini_to_AG_Bus`

## Block 2 -- Local Compute & Math Guard
- `LOCAL_GPU_MODEL`: `none`
- `VRAM_SAFE_GB`: `2.2`
- `VRAM_SKIP_GB`: `4.5`
- `VISION_MAX_DIM_PX`: `1536`
- `MATH_RUNTIME`: `python`

## Block 3 -- Casework & Vault Defaults
- `JURISDICTION`: `Your Jurisdiction (e.g. UK / US / EU)`
- `ROLE_HAT_1`: `Operations Lead`
- `ROLE_HAT_2`: `Committee / Forum Representative`
- `ROLE_HAT_3`: `Formal Advocate / Claimant`
- `POLICY_LIBRARY_DIR`: `./private_local_only/policies`
- `EXPORT_DIR`: `./exports`
- `VAULT_ROOT`: `./vaults`
- `VAULT_INBOX_DIR`: `./bridge/01_Internal_Work/05_Vault_Inbox`
- `SCREENSHOTS_DIR`: `./screenshots`
- `TIER_C_POLICY`: `role_tokens`

## Block 4 -- Audit & Brainstorm Defaults
- `DEFAULT_AUDIT_WINDOW`: `5`
- `CHECKPOINT_CAP_WORDS`: `350`
- `DEFAULT_CREATIVITY_DIAL`: `75%`
- `WIP_LIMIT`: `1`
- `LOCAL_WORKER`: `subagent`
- `SEED_VAULT_PATH`: `./bridge/01_Internal_Work/01_Master_State/SEED_VAULT_MASTER.md`
