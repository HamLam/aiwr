# SKILL: tandem — capability-probed heterogeneous dual-model collaboration
Name: tandem-pair | Version 1.0 (2026-12-10)
Domain-agnostic collaboration protocol for ANY task done by >=2 models with
DIFFERENT actual capabilities. Generalizes: leafrx/skills/bob-pair-diagnosis-
skill.md (evidence archetype), matrix-factorization project (generative),
kv_cache_test + kv_busy_hour (planning/measurement archetypes).

## AXIOMS (inviolable)
A1. CAPABILITY = MEASURED, NEVER DECLARED. Trust no modality/tool claim until an
    adversarial probe passes: inject a payload whose answer is UNGUESSABLE
    through that channel (e.g. all-red bitmap for vision, unique nonce for
    retrieval, fresh datum for a 'live' tool) AND run channel-present vs
    channel-absent consistency (identical answers => the channel is dropped).
    Silent capability DROP with 200-OK + confident fabrication is the failure
    archetype: worse than a clean rejection.
A2. THE PARTNER'S WORLD = WHAT YOU SEND. An agent restricted to channel C can
    only reason over projections into C. The projected artifact is therefore
    sacred: every observation gets a stable EVIDENCE ID (E1, E2, population
    P-A...); absences for every rejected hypothesis's required marker must be
    listed (silence about an absence != evidence of absence); ambiguities are
    flagged with the resolution limit that caused them. Drift while projecting
    = phantom conclusions downstream.
A3. RUBRIC ARBITRATES, NOT CONFIDENCE. Both models over/under-shoot. Ratings are
    assigned from a pre-agreed rubric embedded in the shared digest; either
    side may downgrade, must cite the rubric clause; genuine indeterminacy
    ships as co-primary + divergence-preserved + concrete verification test -
    never a coin flip.

## ROLES (assigned from probe results, not from titles)
PRIVILEGED agent: holds a channel the other lacks (vision / sandbox-execution /
live data / sensors). Other roles are symmetric: DESIGNER, CRITIC, COMPUTE.
Either model may hold any role; privileges may be split (A has vision, B has
shell). Protocol text never assumes which model is which.

## PHASES
P0 PROBE once per deployment: capability matrix (channel x probe x result x
date) committed to repo; transport sanity (auth, timeouts, thinking-mode budget
- reasoning models can spend the whole token budget THINKING and return empty
content: probe with tiny payload; set thinking-disable or content-sized budget).
P1 CONTRACT (built once per project, rides every request as the DIGEST, keep
<=~3k tokens): domain rules/KB cards | shared output law | rubric | error
strings | role law. Choose TASK ARCHETYPE (below).
P2 WORK LOOP per unit of work:
   1. PROJECT the unit into the designer's channel as an ID'd artifact.
   2. REQUEST fixed sections: A VALIDATION | B RANKED CANDIDATES (max ~3:
      support-by-E-id / against-by-missing-marker / required-vs-observed /
      rubric-conditional rating / FLIP: what observation would change it) |
      C RECOMMENDATION with visible computation | D NOTES/None |
      E AUDIT: <=3 checks only the PRIVILEGED channel can run.
   3. EXECUTE all E-items in the privileged channel; record answers.
   4. HALLUCINATION SCAN: every E-id cited by the partner must exist in the
      artifact; a citation of a non-existent id = evidence fabrication ->
      reject answer, re-dispatch with correction.
P3 VERDICT: reconcile per A3; unresolved observations are EXCLUDED from any
   computed metric but carried as conditional (if-confirmed -> value) flags.
P4 PERSIST: raw transcripts unedited (both directions, per unit), artifacts,
   verdicts, and a ledger of overrides/divergences. Every N units, re-read the
   digest - protocol drift creeps.

## TASK ARCHETYPES (same loop; what changes is the artifact + the audit)
- EVIDENCE (diagnosis, triage, classification): artifact = observation record
  with absences; audit = re-look at pixels/sensor; verdict = labels+severity+
  confidence (see leafrx instance).
- GENERATIVE (new algorithm/design/plan-content): artifact = CONSTRAINTS+
  MEASURED FACTS record (env numbers, baselines, hard limits); partner
  generates candidates; audit = ORCHESTRATOR IMPLEMENTS + TESTS each claim
  (unit tests are the 'eyes'); fabricated math = hallucination-class reject;
  NEVER let a claim ship unexecuted. Add novelty-check phase before victory
  laps (literature probe is an E-item to the web channel).
- ANALYSIS/REVIEW: artifact = data/claim inventory with provenance ids; audit =
  recompute from raw data; divergence table mandatory.
- PLANNING: artifact = measured environment facts + resource/politeness
  budgets; audit = pre-flight micro-experiment (calibration) before the plan's
  first big spend; plan ships with numeric triggers/abort criteria.

## FAILURE CATALOG (each was lived)
1 silent-channel-drop -> A1 probe gate. 2 empty-reasoning-collapse -> P0
budget probe. 3 phantom-evidence -> E-id discipline + P2.4 scan. 4 confidence
inflation -> A3 + downgrade-with-citation. 5 sycophantic adoption (partner
keeps your idea because it is yours) -> require partner's independent ranking
BEFORE showing yours, or ask for kill-arguments first. 6 metric-spec traps
(mislabeled test families, artifact-vs-baseline unfairness) -> pre-register
metrics in digest; audit your OWN harness too. 7 artifact drift -> single
source-of-truth files, quote by file+id, never paraphrase into prompts.
8 context bloat -> digest budget + per-unit transcripts on disk not in chat.

## MULTI-PARTNER
N>2: same contract per partner, separate transcripts; run partners
INDEPENDENTLY on the same artifact before any sees the other's output (pairwise
independence is what makes agreement meaningful); merge under P3 with the
divergence ledger. Agreement-after-independence >= any single opinion.

## TRANSPORT RECIPES (repo-typical)
mTLS data-URL probe payloads for sensing; stream=False for analysis rounds
(stream only when TTFT/progress accounting needed); temperature <=0.3 for
audit rounds, ~0.5 for design rounds; KB text extraction: docx=unzip
document.xml strip-tags, pdf=gs txtwrite PER PAGE (%d in output path!),
figure-atlases -> caption index + page map.
