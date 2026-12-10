# leafrx — wild rice leaf disease diagnosis (orchestrator + Bob pair)

## Capability facts (probed 2026-12-10, tools/bob_vision_probe.py)
- Bob's gateway accepts image_url parts with HTTP 200 but SILENTLY DROPS them:
  all-red image -> "blue"; with-image vs without-image answers identical 3/3.
  NEVER let Bob answer from images - he will hallucinate confidently.
- Orchestrator (Flash-Next via OpenCode) is the ONLY eyes: user-attached images
  and files in cases/ are read natively.

## Pair protocol (per case)
1. INTAKE (orchestrator): image -> structured VISUAL FEATURE RECORD:
   lesion shape/color/zones, distribution pattern, position on leaf
   (tip/margin/interveinal/whole), margins, halo/spore/fructification signs,
   texture, severity %, image-quality caveats. Each feature carries its own
   confidence + explicit "cannot determine" list (lighting/angle/resolution).
2. DIFFERENTIAL (Bob, text-only): receives feature record + kb/ files +
   skill.md rules -> ranked differential: diagnosis, justification WITH
   kb-file citations, confidence, discriminating evidence to look for.
3. AUDIT LOOP (orchestrator): re-examine image for each Bob claim (features
   Bob requires but record omitted? contradict? kb misapplied?). Disputed
   features trigger targeted Bob round-2 with the corrected observation.
4. VERDICT (orchestrator): final report = agreed diagnoses, confidence levels,
   dissent preserved verbatim, evidence chain image-feature -> kb-rule -> dx.

## Directory contract
- kb/       user-provided: skill.md (method rules) + knowledge files (dx cards)
- cases/    incoming images + case_NN_features.md (my extraction, verbatim)
- rounds/   Bob transcripts per case (verbatim, both directions)
- reports/  case_NN_report.md final diagnoses
Confidence scale: calibrated words per skill.md when provided; else
high(>0.8)/moderate(0.5-0.8)/low(0.2-0.5)/uncertain(<0.2) + rationale.

## Status
READY pending: (1) skill.md into kb/, (2) knowledge files into kb/,
(3) leaf image(s) attached to chat or dropped in cases/.
