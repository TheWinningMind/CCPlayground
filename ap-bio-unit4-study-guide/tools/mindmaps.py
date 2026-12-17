"""Generate src/40-review-mindmaps.html: one-page mind maps for Unit 4.

Each map: a center illustration (from the contributed mind-map images) with up to 8 branch boxes
(3 on top, 2 at the sides, 3 at the bottom) joined to the center by curved connectors.
Run: python3 tools/mindmaps.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "src" / "40-review-mindmaps.html"

COLORS = ["#0b5c6b", "#d9661a", "#6a3d9a", "#2e7d32", "#1f5fa8", "#b3261e", "#8a6d00", "#13808f"]
# Box slots: (left in, top in, anchor) on a 7.0 x 9.0 in canvas. Center is at (3.5, 4.5).
SLOTS = {"tl": (0.0, 0.0), "tc": (2.4, 0.0), "tr": (4.8, 0.0), "ml": (0.0, 3.75), "mr": (4.8, 3.75),
         "bl": (0.0, 6.55), "bc": (2.4, 6.55), "br": (4.8, 6.55)}
ORDER = ["tl", "tc", "tr", "mr", "br", "bc", "bl", "ml"]
W_BOX = 2.2

MAPS = [
 dict(title="Unit 4 at a Glance", topic="Unit 4", img="Unit_4_Overview_Mind_Map.png", center="Cell Communication<br>&amp; Cell Cycle", branches=[
   ("4.1 Cell communication", ["Direct contact: gap junctions, plasmodesmata, cell&ndash;cell recognition", "Local: paracrine, synaptic, quorum sensing", "Long distance: endocrine hormones in the blood", "Only <b>target cells</b> with the receptor respond"]),
   ("4.2 Three stages", ["<b>Reception:</b> ligand binds receptor, shape change", "<b>Transduction:</b> relay molecules, kinases, second messengers", "<b>Response:</b> enzyme activity or gene expression"]),
   ("4.3 Responses", ["Cytoplasmic: fast, existing proteins", "Nuclear: transcription factors, new proteins", "Phenotype change (SRY, temperature-dependent sex)", "Apoptosis"]),
   ("4.4 Changes in pathways", ["Mutation in any component alters everything <b>downstream</b>", "Stuck ON (gain) vs stuck OFF (loss)", "Drugs and toxins: agonists, antagonists, inhibitors", "Cholera, Ras and cancer, diabetes"]),
   ("4.7 Regulation of the cycle", ["Checkpoints: G<sub>1</sub>, G<sub>2</sub>, M", "Cyclins + Cdks = MPF", "Growth factors, density dependence", "Cancer, p53, apoptosis"]),
   ("4.6 Cell cycle", ["Interphase: G<sub>1</sub>, S, G<sub>2</sub>", "Mitosis: prophase &rarr; telophase", "Cytokinesis: furrow vs cell plate", "Two genetically identical cells"]),
   ("4.5 Feedback", ["Negative: restores set point (homeostasis)", "Positive: amplifies change to an endpoint", "Glucose, temperature, labor, ripening"]),
   ("Big links", ["Growth-factor <b>signaling</b> drives the G<sub>1</sub> checkpoint", "Broken signaling &rarr; cancer or diabetes", "Kinases appear in both halves of the unit"]),
 ]),
 dict(title="Cell Communication", topic="Topic 4.1", img="Cell_Communication_Mind_Map.png", center="Cell<br>Communication", branches=[
   ("Direct contact", ["<b>Gap junctions</b> (animals) and <b>plasmodesmata</b> (plants) join cytoplasms", "Ions and small molecules (cAMP) pass directly", "Heart muscle contracts in unison"]),
   ("Cell&ndash;cell recognition", ["Membrane-bound surface molecules", "Cells must touch", "T-cell receptor binds antigen on MHC", "Embryonic development"]),
   ("Paracrine signaling", ["Secreted <b>local regulators</b>", "Act on nearby cells only", "Growth factors (PDGF at a wound)"]),
   ("Synaptic signaling", ["Electrical signal along the axon", "Neurotransmitter crosses the synaptic cleft", "Binds ligand-gated channels", "Milliseconds"]),
   ("Endocrine (long distance)", ["Hormones travel in the blood", "Reach all cells; only target cells respond", "Insulin, hGH, thyroid hormones, testosterone, estrogen", "Plants: ethylene, auxin"]),
   ("Quorum sensing", ["Bacteria release <b>autoinducers</b>", "Signal rises with population density", "Threshold switches on genes in all cells", "<i>Vibrio fischeri</i> light; biofilms"]),
   ("Specificity", ["Response needs the matching <b>receptor</b>", "Same signal, different cells, different responses"]),
   ("Evolution", ["Chemical signaling is found in bacteria, yeast, plants and animals", "Yeast and human G proteins and kinases are very similar", "Evidence of common ancestry"]),
 ]),
 dict(title="Introduction to Signal Transduction", topic="Topic 4.2", img="Introduction_to_Signal_Transduction_Mind_Map.png", center="Reception &rarr;<br>Transduction &rarr;<br>Response", branches=[
   ("1. Reception", ["Ligand binds the <b>ligand-binding domain</b>", "Receptor changes shape (conformational change)", "Ligand is not changed and usually stays outside"]),
   ("Ligand chemistry", ["Hydrophilic / large &rarr; plasma-membrane receptor", "Hydrophobic (steroids, thyroid hormone, NO) &rarr; intracellular receptor"]),
   ("GPCR", ["7 transmembrane helices", "Activates a <b>G protein</b>: GDP off, GTP on", "G protein &rarr; adenylyl cyclase &rarr; cAMP", "~1/3 of drugs target GPCRs"]),
   ("Receptor tyrosine kinase", ["Monomers <b>dimerize</b>, then autophosphorylate", "Phosphotyrosines activate many relay proteins", "Growth factors, insulin"]),
   ("Ligand-gated ion channel", ["Ligand opens (or closes) a gate", "Na<sup>+</sup>, K<sup>+</sup>, Ca<sup>2+</sup>, Cl<sup>&minus;</sup> flow", "Fast: neurons, muscle"]),
   ("Intracellular receptor", ["In cytoplasm or nucleus", "Hormone&ndash;receptor complex = <b>transcription factor</b>", "Testosterone, estrogen, cortisol"]),
   ("2. Transduction", ["<b>Kinases</b> add phosphate from ATP", "<b>Phosphatases</b> remove it", "Second messengers: cAMP, Ca<sup>2+</sup>, IP<sub>3</sub>", "<b>Amplification</b> at each step"]),
   ("3. Response", ["Enzyme activation, channel opening", "Secretion, cell growth", "Gene expression"]),
 ]),
 dict(title="Signal Transduction Pathways", topic="Topic 4.3", img="Signal_Transduction_Pathways_Mind_Map.png", center="Signal<br>Transduction", branches=[
   ("Cytoplasmic responses", ["Change activity of <b>existing</b> proteins", "Fast (seconds)", "Glycogen breakdown by epinephrine"]),
   ("Nuclear responses", ["Activate <b>transcription factors</b>", "Genes on or off; new proteins", "Minutes to hours; long lasting"]),
   ("Epinephrine pathway", ["GPCR &rarr; G protein &rarr; adenylyl cyclase", "cAMP &rarr; PKA &rarr; phosphorylase kinase", "Glycogen phosphorylase &rarr; glucose"]),
   ("Amplification", ["1 epinephrine &rarr; ~10<sup>8</sup> glucose-1-phosphate", "Each enzyme activates many of the next"]),
   ("Switching off", ["GTPase: G protein hydrolyzes GTP", "Phosphodiesterase: cAMP &rarr; AMP", "Phosphatases remove phosphates"]),
   ("Apoptosis", ["Programmed, orderly cell death", "Webbing between fingers", "<i>C. elegans</i>: 131 cells die"]),
   ("Phenotype change", ["Quorum sensing", "<i>SRY</i> and sex determination", "Temperature-dependent sex (turtles)", "Morphogens, Hox genes"]),
   ("Specificity", ["Cells differ in receptors, relay and response proteins", "Pathways branch and cross-talk"]),
 ]),
 dict(title="Changes in Signal Transduction Pathways", topic="Topic 4.4", img="Changes_in_Pathways_Mind_Map.png", center="Changes in<br>Pathways", branches=[
   ("Golden rule", ["Change affects only components <b>downstream</b>", "Upstream components work normally", "Downstream depends, upstream&rsquo;s unaffected"]),
   ("Loss of function", ["Component stuck OFF", "No response even with signal", "Receptor cannot bind ligand"]),
   ("Gain of function", ["Component stuck ON", "Response without signal", "G protein cannot hydrolyze GTP"]),
   ("Receptor mutations", ["Ligand-binding, transmembrane or intracellular domain", "Androgen insensitivity", "HER2 overexpression"]),
   ("Ras and cancer", ["Mutant Ras locked to GTP", "Constant division signal", "~30% of cancers; proto-oncogene &rarr; oncogene"]),
   ("Drugs", ["<b>Agonist</b> activates (albuterol)", "<b>Antagonist</b> blocks (beta-blockers)", "Enzyme inhibitors (sildenafil, imatinib)", "Competitive vs noncompetitive curves"]),
   ("Toxins", ["Cholera: G<sub>s</sub> stuck ON, Cl<sup>&minus;</sup> and water lost", "Pertussis: G<sub>i</sub> stuck OFF", "Organophosphates: ACh stays"]),
   ("Diseases", ["Type 1 diabetes: no ligand", "Type 2: poor response", "Graves&rsquo; disease: antibody agonist"]),
 ]),
 dict(title="Feedback", topic="Topic 4.5", img="Feedback_Mind_Map.png", center="Feedback", branches=[
   ("Parts of a loop", ["Stimulus &rarr; receptor &rarr; control center &rarr; effector &rarr; response", "Response feeds back on the stimulus"]),
   ("Negative feedback", ["Response <b>opposes</b> the stimulus", "Returns to the <b>set point</b>", "Maintains <b>homeostasis</b>"]),
   ("Positive feedback", ["Response <b>amplifies</b> the stimulus", "Moves away from the set point", "Needs an <b>endpoint</b>"]),
   ("Negative examples", ["Insulin and glucagon (blood glucose)", "Thermoregulation (hypothalamus)", "Thyroid hormone, ADH"]),
   ("Positive examples", ["Labor: oxytocin", "Lactation: prolactin, oxytocin", "Fruit ripening: ethylene", "Blood clotting"]),
   ("Plants and cells", ["ABA closes stomata in drought", "<i>trp</i> operon: product shuts off its genes", "Feedback inhibition of enzymes"]),
   ("When feedback fails", ["Diabetes", "Hyper/hypothyroidism", "Heat stroke"]),
   ("Graph shapes", ["Negative: oscillates around set point", "Positive: rises steeply to an endpoint"]),
 ]),
 dict(title="The Cell Cycle and Mitosis", topic="Topic 4.6", img="Cell_Cycle_Mind_Map.png", center="Cell Cycle<br>&amp; Mitosis", branches=[
   ("Interphase", ["G<sub>1</sub>: growth, normal functions", "S: <b>DNA replication</b>", "G<sub>2</sub>: proteins and centrosomes for mitosis", "About 90% of the cycle"]),
   ("Prophase &amp; prometaphase", ["Chromatin condenses", "Spindle forms; nucleoli vanish", "Envelope fragments; kinetochores attach"]),
   ("Metaphase &amp; anaphase", ["Chromosomes on the <b>metaphase plate</b>", "Cohesins cut; sister chromatids separate", "Pulled to opposite poles"]),
   ("Telophase &amp; cytokinesis", ["Nuclei and nucleoli re-form", "Animal: cleavage furrow (actin)", "Plant: cell plate (Golgi vesicles)"]),
   ("Roles of mitosis", ["Growth", "Tissue repair", "Asexual reproduction", "Two genetically identical cells"]),
   ("Chromosome terms", ["Chromatin: DNA + histones", "Sister chromatids joined at centromere", "Count centromeres = chromosomes"]),
   ("G<sub>0</sub>", ["Nondividing state", "Neurons, heart muscle", "Liver cells can reenter"]),
   ("Data skills", ["Mitotic index = dividing &divide; total", "Time in stage = fraction &times; cycle length", "DNA content: 1x &rarr; 2x &rarr; 1x"]),
 ]),
 dict(title="Regulation of the Cell Cycle", topic="Topic 4.7", img="Regulation_of_Cell_Cycle_Mind_Map.png", center="Regulating<br>the Cycle", branches=[
   ("G<sub>1</sub> checkpoint", ["Size, nutrients, growth factors, DNA damage", "Most important checkpoint", "Fail &rarr; G<sub>0</sub>, repair or apoptosis"]),
   ("G<sub>2</sub> checkpoint", ["DNA fully and correctly replicated?", "MPF needed to pass"]),
   ("M checkpoint", ["All kinetochores attached to both poles?", "Delays anaphase", "Prevents aneuploidy"]),
   ("Cyclins &amp; Cdks", ["Cdk: kinase, constant amount", "Cyclin: rises and falls", "Cyclin + Cdk = <b>MPF</b>", "Cyclin degraded in anaphase"]),
   ("External signals", ["Growth factors (PDGF)", "Density-dependent inhibition", "Anchorage dependence"]),
   ("Cancer", ["Proto-oncogene &rarr; oncogene (accelerator)", "Tumor suppressor lost (brakes)", "Benign vs malignant; metastasis"]),
   ("p53 and Rb", ["p53 halts G<sub>1</sub>, repairs DNA, triggers apoptosis", "Rb blocks S-phase entry until phosphorylated"]),
   ("Key experiments", ["Rao &amp; Johnson cell fusion", "Masui &amp; Markert: MPF", "Hunt: cyclins; Hartwell, Nurse"]),
 ]),
]

def path_d(cx, cy, bx, by):
    mx, my = (cx + bx) / 2, (cy + by) / 2
    return f"M{cx:.0f},{cy:.0f} Q{mx:.0f},{cy:.0f} {bx:.0f},{by:.0f}" if abs(by - cy) > 60 else f"M{cx:.0f},{cy:.0f} L{bx:.0f},{by:.0f}"

def one_map(m):
    cx, cy = 350, 495
    links, boxes = [], []
    for i, (head, items) in enumerate(m["branches"]):
        slot = ORDER[i]
        x, y = SLOTS[slot]
        col = COLORS[i % len(COLORS)]
        bx = x * 100 + W_BOX * 50
        by = {"t": y * 100 + 110, "m": y * 100 + 120, "b": y * 100 + 60}[slot[0]]
        links.append(f'<path d="{path_d(cx, cy, bx, by)}" stroke="{col}" stroke-width="5" fill="none" stroke-linecap="round" opacity="0.85"/>')
        lis = "".join(f"<li>{t}</li>" for t in items)
        boxes.append(f'<div class="mm-b mm-{slot}" style="left:{x}in;top:{y}in;border-color:{col}"><h5 style="background:{col}">{head}</h5><ul>{lis}</ul></div>')
    svg = f'<svg class="mm-links" viewBox="0 0 700 885" preserveAspectRatio="none">{"".join(links)}</svg>'
    center = (f'<div class="mm-c"><img src="img/user/{m["img"]}" alt=""><div class="mm-ct">{m["center"]}</div></div>')
    return (f'<section class="mmpage"><div class="mm-head"><span class="mm-topic">{m["topic"]}</span><span class="mm-title">{m["title"]}</span></div>'
            f'<div class="mmap">{svg}{center}{"".join(boxes)}</div></section>')

INTRO = '''<section class="subunit">
  <div class="lbl">Review</div>
  <div class="ttl">Unit 4 Review</div>
  <div class="topics">Mind Maps<br>Similarities &amp; Differences<br>Who Am I? Vocabulary Challenge</div>
  <div class="contents">Use these pages after you finish the notes and practice questions in each sub-unit, and again in the week before a test. Answers to the Who Am I? clues are in the Answers section.</div>
</section>

<section class="topic">
  <div class="eyebrow">Review &middot; Part 1</div>
  <h1>Mind Maps</h1>
  <p>Each of the next eight pages summarizes one topic on a single page, with the big idea in the center and the key facts on the branches. The first map shows the whole unit and how its two halves connect.</p>
  <div class="box tip"><div class="label">How to Study with a Mind Map</div>
    <ol>
      <li><b>Read the whole map once</b>, then trace each branch back to the center and say aloud how it connects.</li>
      <li><b>Cover one branch</b> with a sheet of paper and recite everything on it. Uncover it and check.</li>
      <li><b>Redraw the map from memory</b> on blank paper. Fill in what you missed in a different color.</li>
      <li><b>Find links between maps.</b> Kinases, receptors and growth factors appear on several maps. Why?</li>
    </ol>
  </div>
  <div class="box mnem"><div class="label">Color code</div><p>Each branch has its own color. The same idea keeps its color wherever it appears on a map, so you can find it quickly.</p></div>
</section>
'''

if __name__ == "__main__":
    OUT.write_text(INTRO + "\n".join(one_map(m) for m in MAPS) + "\n")
    print("wrote", OUT, len(MAPS), "maps")
