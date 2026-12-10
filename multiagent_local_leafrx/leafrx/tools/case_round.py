"""One Bob round for one case: digest + feature record -> differential analysis."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "..", "stress"))
from lib.client import Client  # noqa: E402

CERT = "/common/user_certificates/l/lamx0031"

SYS = (open(os.path.join(ROOT, "kb", "digest.md")).read() + """

ROLE: You are Bob, the text-side pathologist of a two-agents pair. You are NOT given
images (your gateway is vision-blind) - the orchestrator's FEATURE RECORD is your
entire visual evidence. Respond with, exactly these sections:
A. VALIDATION: your Step-1 verdict from the record.
B. DIFFERENTIAL (ranked, top 3 max): per candidate: support features (F-numbers),
   against features (what the record does/doesn't show), required-vs-observed
   diagnostic markers, conditional confidence (High/Medium/Low-lab per rules),
   and what observation would flip it.
C. PRIMARY RECOMMENDATION + severity % and class with arithmetic from the record.
D. CO-INFECTION/SECONDARY notes or None.
E. AUDIT QUESTIONS for the orchestrator's eyes: max 3 checks she should re-run on the
   image to confirm/refute your top differential.
Obey the KB strict-accuracy string rule if evidence is insufficient. No features
invented beyond the record.""")

CASE = sys.argv[1]          # e.g. case_01_Leaf_1
feats = open(os.path.join(ROOT, "cases", "%s_features.md" % CASE)).read()
bob = Client("https://semantic.msi.umn.edu/v1", "Qwen3.8-27B-NVFP4",
             cert_file=CERT, timeout=600,
             extra_body={"chat_template_kwargs": {"enable_thinking": False}})
r = bob.chat([{"role": "system", "content": SYS},
              {"role": "user", "content": feats}],
             max_tokens=3500, temperature=0.2, stream=False)
text = r["text"] or "[reasoning-only %s tok]" % r["completion_tokens"]
out = os.path.join(ROOT, "rounds", "%s_bob.md" % CASE)
with open(out, "w") as f:
    f.write(text)
print("saved %s (out=%s tok, %.0fs)" % (out, r["completion_tokens"], r["total_s"]))
