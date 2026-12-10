# Gem6 — Google Gem → Skill transfer

These files are needed when transferring a Google Gem to a skill:

| File | Role in the transfer |
|---|---|
| `skill.docx` | The skill file — the converted Gem instruction set |
| `validation_examples.txt` | Part of the skill instruction set — the Gem's image validation rules, incl. the exact actions and error strings for invalid input |
| `Pictorial_Guide.pdf` | Knowledge file (reference material the skill relies on) |
| `WildRice_diseases_CCM_v2_compressed.pdf` | Knowledge file (reference material the skill relies on) |

## Downsides when transferring a Gem to a skill

1. **We can't lock down the model.** A Gem runs on the model behind the Google
   account; once converted to a skill, execution uses whatever model the user's
   environment happens to provide — the quality and behavior of the result is
   no longer controlled by the skill author.
2. **The user needs to install the skill bundle in order to share the "skill".**
   The skill file alone is not enough to share. The bundle includes all the
   knowledge files plus a skill file, which is the `skill.docx` file — all of it
   must be installed for the skill to work on the receiving side.
