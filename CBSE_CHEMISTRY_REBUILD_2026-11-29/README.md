# CBSE Class 12 Chemistry — fresh source-based reconstruction

Status: Phase 1 initialized. No previous extraction data or verification status is reused. Counts are unknown until established from the source. No final document exists yet.

## Authorities
- Original repository PDF: exact question-content authority; never modify.
- Original repository JPG: visual layout authority; never modify.
- See `source_inventory.csv` for byte identities.

## Preservation and resumption
All text/ledger changes are saved on disk. Process at most 10 parent question occurrences per batch; retain all subparts/ORs and repeated occurrences. A Verified status requires a complete source-image comparison. Do not promote raw selectable text automatically.

Use `scripts/persist.py CHECKPOINT_NAME` for validation, deterministic content manifests, two recovery-copy locations, commit, and reopening checks. See latest checkpoint and `progress_manifest.json` before resuming. The commit ID is stored after the content commit (self-referential commit IDs cannot be embedded in their own commit); Git history also supplies provenance.

Backups: project `backups/` plus separate repository-level `CBSE_CHEMISTRY_RECOVERY_BACKUPS/`. Archives omit backups, installed environments, source-page render caches, and final rendering work caches; they include original-source identity and verify originals in their repository location. These are local recovery copies, not independent off-machine storage. Remote checkpoint pushes, if successful, are recorded explicitly. Original sources already exist in Git.

`working/` is for nonfinal proof work only. Mandatory final filenames are created only after verification and audit gates pass. No incomplete proof will be labeled final.

## Status interpretation
Unknown counts are null. Zero verified does not mean historical work was wrong; it means none has been newly verified here. Every unresolved item remains in the ledger and uncertainty report. The same agent adopts extraction and audit roles sequentially; no independent second agent is used.
