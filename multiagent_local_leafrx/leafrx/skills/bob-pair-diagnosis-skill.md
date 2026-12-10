# SKILL: bob-pair-diagnosis — Paired (visioned+blind LLM) specimen diagnosis
> DOMAIN INSTANCE of the generic protocol: tandem-pair-skill.md (same folder).
> (this file = the EVIDENCE archetype's wild-rice instantiation).
Name: bob-pair-diagnosis
Version: 1.0 (2026-12-10, distilled from the leafrx wild-rice run: 5 images,
7 specimens, 0 process failures)
You = the ORCHESTRATOR (the visioned agent). Partner = "Bob" (or any text-only
collaborator reached over a chat-completions gateway).

## WHEN TO USE
- Specimen/image diagnosis tasks where the pair has one visioned agent and one
  strong text-reasoning agent with a knowledge base.
- Any task where one collaborator's actual capabilities are UNVERIFIED - this
  skill's step 0 makes that non-optional.

## HARD CONSTRAINTS (learned the hard way)
1. PROBE SENSING BEFORE TRUSTING IT. A chat gateway may return HTTP 200 for
   multimodal payloads while SILENTLY DROPPING the images. Test with a machine-
   made image with an unguessable answer (all-red bitmap -> color question) AND a
   with-image vs without-image consistency run. Fabrication-through-200 is worse
   than rejection. Never let the blind partner opine on pixels.
2. Reasoning-mode partners can spend the whole token budget THINKING and return
   empty content. Always pass the thinking-disable switch (e.g.
   chat_template_kwargs {"enable_thinking": false}) and size max_tokens for
   CONTENT.
3. The blind partner may only reference YOUR observations: require feature IDs
   (F1, F2, P-A...) in every justification. Any claim citing an unrecorded
   feature = fabricated evidence -> reject and bounce.
4. Confidence inflation is expected from both sides. The rubric, not enthusiasm,
   arbitrates. Orchestrator may DOWNGRADE the partner's or its own rating, but
   must cite the rubric clause it used.
5. Document divergence; never smooth it. Genuine indeterminacy ships as
   co-primary/alternate + unresolved flag, not as a coin flip.

## STEP 0 — READINESS (once per deployment)
1. Probe partner sensing (constraint 1). Record result in repo.
2. Verify transport: model id, mTLS cert path, streaming not required for
   analysis rounds, ~2-20 s per round is normal.
3. Ingest KB into text: docx = unzip word/document.xml, strip tags; pdf =
   `gs -sDEVICE=txtwrite -o out-%d.txt in.pdf` PER PAGE (single-file output
   silently keeps only one page). Figure-atlas PDFs: extract caption index +
   figure->page map.
4. Compose kb/digest.md: validation error strings, candidate-condition cards with
   discriminating markers + confusion pairs, severity scale, confidence rubric,
   output-format law. Target <= ~3k tokens (it rides every request).

## CASE PROTOCOL (repeat per image)
1. VIEW (orchestrator only). Write cases/case_NN_<img>_features.md with:
   - tissue verification against KB profile (or emit KB's exact validation error
     string and STOP);
   - numbered FEATURES (shape/color/zones/margins/pattern), POSITIONAL anchors,
     explicit ABSENCE list for every look-alike's required marker,
     image-quality limits, unresolved-ambiguity flags;
   - raw severity INPUTS (area fractions) but let arithmetic happen in the
     partner's work-step;
   - multi-specimen images: per-specimen sections (never one blended reading).
2. DISPATCH (partner): system = digest + role law: sections
   A VALIDATION / B DIFFERENTIAL (top 3: support-by-F-id, against-by-missing-
   marker, required-vs-observed, conditional confidence, FLIP observation) /
   C PRIMARY + severity arithmetic + class / D co-infection or None /
   E AUDIT QUESTIONS (<=3 checks only the eyes can re-run). temperature ~0.2.
3. AUDIT: execute EVERY E-question against the image; answer from evidence.
   Check partner's B for F-refs that do not exist (hallucination scan).
4. VERDICT: reconcile:
   - partner right + your eyes confirm -> adopt with its confidence;
   - marker you cannot confirm at resolution -> downgrade citing rubric;
   - population genuinely between two profiles -> co-primary + lab note;
   - anything unresolved -> flag as unresolved, EXCLUDE from severity with a
     conditional (if-confirmed) value.
5. REPORT per domain skill's output law (here: [SPECIMEN TRACE] block + one
   9-column table; severity = lesions+chlorosis+necrosis per scale wording).
   Save to results/; transcripts to rounds/ both directions.

## FILE CONTRACT
cases/case_NN_<img>_features.md   (your extraction, verbatim source of truth)
rounds/case_NN_<img>_bob.md       (partner raw answer, no editing)
results/case_NN_<img>_report.md   (trace block + final table)
results/SUMMARY.md                (master table, overrides + divergences listed)
tools/                            (sensing probe + per-case driver scripts)

## GOTCHES
- Do not paraphrase features INTO the dispatch outside the record; the record is
  the partner's entire world - drift = phantom diagnoses.
- Senescent/physiological washes can mimic disease - check KB for host-state
  caveats before crediting a pathogen.
- Cultivar/context-dependent diagnoses (genetics-based disorders) require stated
  context; absent context = context-flag in secondary notes, not a silent pick.
- Resolution floors: state per-feature what magnification COULD not decide
  (structure morphology, exudate droplets, sub-mm bodies) and let that set the
  confidence ceiling + a concrete lab test.
- Keep domain skill's exact required strings (validation errors, 'not enough
  reliable information') byte-for-byte; out-of-list conditions only as flagged
  general information.
- Multi-leaf image != one specimen (count blades first).
- After N cases, re-read the domain skill once: protocol drift creeps.
