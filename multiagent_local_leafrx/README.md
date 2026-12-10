# multiagent_local_leafrx — two-model (pair) wild-rice diagnosis project

Self-contained snapshot of the **leafrx** collaboration between a vision-capable
orchestrator model and a text-only partner model ("Bob", Qwen3.8-27B-NVFP4 served
over the MSSI vLLM gateway). Produced 2026-12-10: 5 images / 7 specimens diagnosed,
every verdict backed by an evidence chain (observation record → partner transcript
→ report).

## Layout

| Path | Contents |
|---|---|
| `leafrx/kb/` | Source knowledge base: `skill.docx` (+ extracted `skill.md`), the two UMN reference PDFs (+ Ghostscript-extracted `guide_all.txt`, `ccm-*.txt`), and `digest.md` — the ~2.7k-token contract injected into every partner request |
| `leafrx/cases/` | The 5 input images + verbatim orchestrator feature records (`*_features.md`) — the partner's ONLY view of the specimens |
| `leafrx/rounds/` | Unedited partner transcripts (`*_bob.md`), one per case |
| `leafrx/results/` | Per-case diagnostic reports (SPECIMEN TRACE + 9-column tables) and `SUMMARY.md` (master table incl. confidence overrides and preserved divergences) |
| `leafrx/skills/` | `tandem-pair-skill.md` (generic dual-model protocol) + `bob-pair-diagnosis-skill.md` (this domain's instance) |
| `leafrx/tools/` | `bob_vision_probe.py` (capability sensing) + `case_round.py` (per-case dispatch driver) |
| `stress/lib/` | Vendored minimal copy of the shared mTLS client library that `case_round.py` imports as `ROOT/../stress/lib` — the tooling runs out of the box from this folder |

## Pair protocol in one paragraph

The gateway silently drops image parts (verified — `bob_vision_probe.py`), so the
orchestrator is the only "eyes": it writes numbered feature records (including an
explicit absence list for every look-alike disease); the partner reasons strictly
over those IDs (a citation of an unrecorded ID is rejected as fabricated evidence)
and answers in a fixed schema ending in ≤3 audit questions, which the orchestrator
must actually re-run against the image before any verdict ships. Confidence is set
by the rubric, not enthusiasm; disagreements are preserved, not averaged.

## Running the tools (MSI cluster only)

```
cd leafrx/tools
python3 case_round.py case_NN_<name>        # one partner round -> ../rounds/
python3 bob_vision_probe.py                 # sensing probe
```

Requirements: the MSSI mTLS certificate must be present at the `CERT` path set in
`case_round.py` / `bob_vision_probe.py` (`/common/user_certificates/<letter>/<username>`
on the UMN MSI cluster). No credential bytes are stored in this repository — only
that path constant.
