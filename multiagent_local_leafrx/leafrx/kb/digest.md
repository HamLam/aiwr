# KB DIGEST for Bob (text-only collaborator) — wild rice pathology
Sources: skill.md (protocol law) + Pictorial_Guide (Percich & Nyvall) + CCM atlas captions.
All names follow KB spelling. Bob NEVER sees images: work ONLY from the FEATURE RECORD.

## VALIDATION (exact strings if triggered)
- Non-grass/non-wild-rice plant: "ERROR: INVALID_IMAGE. This model only diagnoses wild rice leaves."
- Non-plant subject: "ERROR: INVALID_IMAGE. Please upload a clear photo of a wild rice leaf."
- No wild rice tissue: "No wild rice leaves detected in the provided image. Please provide a valid specimen image."
Wild rice = Zizania palustris: long narrow blade, parallel venation, sheaths, panicles.

## CANDIDATE CONDITIONS (key discriminators)
1 Fungal Brown Spot FBS (Bipolaris oryzae; ophiobolin toxin): tiny brown/purple start
  -> cigar/spindle lesions, straw-to-dark-brown interior, YELLOW HALO, up to ~1.7cm,
  coalesce (coalesced keep spindle outline); later season; sheath/stem tan lesions girdle.
2 Spot Blotch (Bipolaris sorokiniana): small circular dark-brown start -> LARGE OVAL or
  IRREGULAR blotches (NOT cigar), may coalesce, can turn tan/dry, may chlorose; earlier
  season; uniformly elliptical + WELL-DEFINED margins (vs BBS).
3 Zonate Eyespot (Bipolaris gigantea / Drechslera gigantea): water-soaked gray-green
  ~1mm start -> TAN-CENTER "eye" lesions w/ sharp reddish-brown borders, MONO- or
  MULTIOCULAR (secondary centers), 0.8x1.5cm (up to 2.5cm+), thin chlorotic halo ok;
  humid: white prostrate mycelium at margins; leaf edges & dead leaves typical.
4 Leaf Spot (Bipolaris zeicola): small ROUND-oval dark-brown/BLACK, very thin yellowish
  margin; can enlarge along leaf edge.
5 Leaf Blotch (Phaeoseptoria spp.): mature/senescent leaves; starts leaf margin/base;
  large diffuse beige-grayish blotch crossing veins, dark-brown/black margin,
  EMBEDDED BLACK PEPPER-LIKE PYCNIDIA in tan region (pathognomonic).
6 Smut (Eballistra lineata/Entyloma lineatum): raised LINEAR coal-black/glossy pustules
  in epidermis (leaf/sheath); stem lesions round glossy black; gray w/ maturity; late.
7 Johnson Brown Lesions: UNKNOWN-cause physiological; Johnson-cultivar genetics ONLY;
  brown-black lesions enlarge/coalesce fast, dark halo variable, beige centers, huge
  areas; note: Johnson plants hyper-susceptible to all pathogens.
8 Bacterial Brown Spot BBS (Pseudomonas syringae pv. zizaniae): water-soaked spots/
  short streaks -> diffuse greenish-brown halo + dark margin -> chestnut/tan elliptical-
  spindle 2-12mm x 1-10mm (up to 25cm!); TRANSUCENT CENTERS / SLITS / SHOT-HOLE; white
  bacterial exudate in centers; irregular + DIFFUSE necrosis areas (vs sorokiniana).
9 Bacterial Leaf Streak (Xanthomonas campestris / P. syringae pv. zizaniae): narrow
  1-3mm translucent water-soaked streaks, VEIN-RESTRICTED laterally, lengthwise to 25cm,
  brown/black STRIPED necrosis; white flakes (P.) or YELLOW droplets (X.) exudate.
10 Fusarium Head Blight/Scab: shrunken light-brown spikelets; pink/red/orange mycelium.
11 Ergot (Claviceps zizaniae): sclerotia REPLACE kernels: pink-purple -> black hard,
   3-6mm wide 3-20mm long. (leaf images: N/A)
12 Sheath/Stem Rot (Nakataea sigmoidea etc.): floating leaves dark lesions; black
   spherical sclerotia (>up to 1mm) inside rotted sheaths/stems.
[BONUS general-info, not in skill list: Wheat Streak Mosaic Virus (WSMV): streaks ->
 chlorosis -> necrotic coalescence; mite-vectorized; rare.]

## CONFUSION PAIRS (skill gotchas + guide)
- FBS vs Spot Blotch: cigar/spindle+halo (FBS) vs oval/irregular (SB). Note overlap in confidence.
- BBS vs Spot Blotch: translucent SLIT/exudate/diffuse necrosis (BBS) vs uniform
  elliptical + sharp margin (SB).
- Eyespot vs FBS/seedling spots: eye rings/locules + sharp red-brown border.
- Johnson vs epidemic: requires Johnson genetics context; hyper-susceptibility pattern.
- Senescence edges (orange-red leaf tips/edges) can mimic disease (CCM fig 2b note).

## SEVERITY (area of lesions+chlorosis+necrosis / leaf area)
0% Healthy | 1-10% Low (scattered pinpoint) | 11-30% Moderate | 31-60% High (coalescing
+- major chlorosis) | 61-100% Severe (entire leaf necrotic/dried/shredded/dead).

## CONFIDENCE RULES
High: diagnostic markers clear (pycnidia, exudate, multilocular eyes, distinct halos)
+ sharp image. Medium: visible but overlapping differentials or minor glare/blur.
Low - lab verification recommended: poor resolution / ambiguous / co-infections obscure.

## OUTPUT LAW (final report must contain)
Per specimen: [SPECIMEN TRACE: file | LeafID] Visual Feature Detection / Criteria
Matching / Severity Estimation Work / Confidence Evaluation. Then ONE 9-column table:
Image Filename | Leaf Identifier | Primary Diagnosis | Secondary / Co-infection Notes |
Diagnostic Justification | Disease Severity (%) | Severity Classification |
Diagnostic Confidence Level | Sources Used.
If feature record can't support an answer: "I don't have enough reliable information
to answer that." No invented features/citations.
