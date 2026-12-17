"""Generate src/41-review-compare.html: Similarities and Differences for Unit 4.
Run: python3 tools/compare.py
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "src" / "41-review-compare.html"

# (topic, A, B, similarities, [(feature, A, B)], exam tip)
C = [
("4.1", "Paracrine signaling", "Endocrine signaling",
 ["Both use secreted chemical signals that travel through extracellular fluid", "Both act only on target cells that have the matching receptor", "Both can trigger signal transduction pathways inside the target cell"],
 [("Distance", "Short: cells near the secreting cell", "Long: anywhere the blood reaches"),
  ("Signal", "Local regulator (e.g., growth factor)", "Hormone (e.g., insulin, testosterone)"),
  ("Route", "Diffuses through extracellular fluid", "Carried in the circulatory system"),
  ("Speed and duration", "Fast, short-lived", "Slower to arrive, longer-lasting"),
  ("Example", "PDGF stimulates fibroblasts at a wound", "Insulin from the pancreas acts on liver and muscle")],
 "Classify by <b>distance and route</b>: through the blood = endocrine; nearby cells only = paracrine."),
("4.1", "Synaptic signaling", "Endocrine signaling",
 ["Both release a chemical signal that binds receptors on target cells", "Both coordinate the activity of distant parts of a multicellular body", "Both depend on receptor specificity"],
 [("Signal", "Neurotransmitter", "Hormone"),
  ("Path", "Crosses a narrow synaptic cleft (20&ndash;40 nm)", "Travels in the blood"),
  ("Targets", "One specific cell at the synapse", "Every cell with the receptor"),
  ("Speed", "Milliseconds", "Seconds to hours"),
  ("Signal along the cell", "Electrical (action potential) along the axon", "Chemical only")],
 "A neuron signals <b>electrically along the axon</b> but <b>chemically across the synapse</b>."),
("4.1", "Gap junctions", "Plasmodesmata",
 ["Both are channels that directly connect the cytoplasm of adjacent cells", "Both let ions and small signaling molecules (e.g., cAMP) pass between cells", "Both allow cells to coordinate without releasing signals outside the cell"],
 [("Organisms", "Animals", "Plants"),
  ("Structure", "Connexin protein channels joining two plasma membranes", "Membrane-lined channels through the cell walls, with a desmotubule of ER"),
  ("Passes through a cell wall?", "No (animal cells have no wall)", "Yes"),
  ("Largest cargo", "Ions, small molecules", "Water, solutes, some RNAs and proteins"),
  ("Example", "Heart muscle contracting in unison", "Signals spreading between leaf cells")],
 "Both count as <b>direct-contact</b> signaling, not local or long-distance signaling."),
("4.2", "G protein-coupled receptor (GPCR)", "Receptor tyrosine kinase (RTK)",
 ["Both are plasma-membrane receptors for hydrophilic ligands", "Both change shape when the ligand binds", "Both start signal transduction pathways that amplify the signal", "Both are targets of many drugs and both can contribute to disease when mutated"],
 [("Structure", "One polypeptide crossing the membrane 7 times", "Single-pass monomers that pair into a dimer"),
  ("Activation", "Activates a G protein (GDP replaced by GTP)", "Dimerization and autophosphorylation of tyrosines"),
  ("Enzyme activity", "None itself; works through G protein and effector enzyme", "Is itself a kinase"),
  ("Relay proteins activated", "Usually one effector pathway (e.g., adenylyl cyclase)", "Many different relay proteins at once"),
  ("Typical ligands", "Epinephrine, glucagon, odorants, light", "Growth factors, insulin")],
 "If a question describes <b>dimerization or tyrosine phosphorylation</b>, it is an RTK; <b>GTP/GDP</b> points to a GPCR."),
("4.2", "Ligand-gated ion channel", "Intracellular receptor",
 ["Both are receptor proteins with a specific ligand-binding site", "Both change shape when the ligand binds", "Both produce a cellular response without a G protein"],
 [("Location", "Plasma membrane", "Cytoplasm or nucleus"),
  ("Ligands", "Hydrophilic (e.g., acetylcholine)", "Hydrophobic (steroids, thyroid hormone, NO)"),
  ("Action", "Opens or closes a gate for ions", "Hormone&ndash;receptor complex acts as a transcription factor"),
  ("Response", "Change in membrane potential", "Change in gene expression"),
  ("Speed", "Milliseconds", "Minutes to hours")],
 "Match the receptor to the ligand&rsquo;s <b>polarity</b>: nonpolar ligands cross the membrane."),
("4.2", "Protein kinase", "Protein phosphatase",
 ["Both are enzymes that act on other proteins", "Both change the shape and activity of their target proteins", "Both act in phosphorylation cascades and work together to control signaling"],
 [("Action", "Adds a phosphate group", "Removes a phosphate group"),
  ("Phosphate source / product", "Takes phosphate from ATP (ATP &rarr; ADP)", "Releases inorganic phosphate (P<sub>i</sub>)"),
  ("Usual effect", "Switches target ON", "Switches target OFF"),
  ("Role in pathway", "Relays and amplifies the signal", "Ends the signal so the cell can reset"),
  ("If it fails", "Pathway cannot be activated", "Response lasts too long")],
 "&ldquo;Kinase adds, phosphatase subtracts.&rdquo; A missing phosphatase <b>prolongs</b> the response."),
("4.2", "First messenger", "Second messenger",
 ["Both carry signal information", "Both act by binding specific proteins", "Both are part of the same pathway"],
 [("What it is", "The extracellular ligand (hormone, neurotransmitter)", "Small intracellular molecule or ion"),
  ("Location", "Outside the cell", "Inside the cell (cytosol)"),
  ("Examples", "Epinephrine, glucagon", "cAMP, Ca<sup>2+</sup>, IP<sub>3</sub>"),
  ("Made by", "Another cell (e.g., adrenal gland)", "The target cell (e.g., adenylyl cyclase makes cAMP)"),
  ("Binds", "The receptor", "Relay proteins (e.g., protein kinase A)")],
 "Second messengers are <b>small and water-soluble</b>, so they spread quickly and amplify the signal."),
("4.3", "Cytoplasmic response", "Nuclear response",
 ["Both are possible outcomes of signal transduction", "Both can follow a phosphorylation cascade", "Both change the cell&rsquo;s behavior"],
 [("What changes", "Activity of existing proteins", "Which genes are expressed"),
  ("Key final protein", "Enzyme, channel or cytoskeletal protein", "Transcription factor"),
  ("New proteins made?", "No", "Yes"),
  ("Speed", "Seconds", "Minutes to hours"),
  ("Example", "Glycogen breakdown after epinephrine", "Cell division after a growth factor")],
 "If new proteins appear <b>hours later</b>, the response involved gene expression."),
("4.3", "Apoptosis", "Necrosis",
 ["Both end in the death of a cell", "Both remove the cell from the tissue", "Both can follow severe damage"],
 [("Cause", "Signal-driven, programmed", "Injury (toxins, lack of oxygen, trauma)"),
  ("Process", "Cell shrinks, DNA fragments, membrane blebs", "Cell swells and bursts"),
  ("Cell contents", "Packaged in apoptotic bodies", "Spill into the tissue"),
  ("Inflammation", "None", "Yes"),
  ("Role", "Development, removing damaged or infected cells", "Not regulated; harmful")],
 "Apoptosis is a <b>normal, regulated</b> process, not just a cell dying."),
("4.4", "Agonist", "Antagonist",
 ["Both bind a receptor, often at the ligand-binding site", "Both are used as drugs", "Both change how a cell responds to its natural signal"],
 [("Effect on receptor", "Activates it", "Blocks it without activating it"),
  ("Mimics the ligand?", "Yes", "No"),
  ("Response", "Increased (signal without the ligand)", "Reduced (ligand cannot bind)"),
  ("Dose&ndash;response curve", "Response with no natural ligand", "Competitive: curve shifts right; max still reachable"),
  ("Example", "Albuterol on airway &beta;<sub>2</sub> receptors", "Propranolol (beta-blocker) on heart receptors")],
 "A <b>competitive</b> antagonist can be overcome by adding much more ligand."),
("4.4", "Type 1 diabetes", "Type 2 diabetes",
 ["Both cause high blood glucose", "Both disrupt the negative feedback loop that controls blood glucose", "Both involve the insulin signaling pathway"],
 [("Defect", "Missing ligand: no insulin", "Target cells respond poorly (insulin resistance)"),
  ("Cause", "Autoimmune destruction of &beta; cells", "Receptor or downstream signaling defects; lifestyle and genetic factors"),
  ("Blood insulin", "Low", "Normal or high (at first)"),
  ("Pathway component", "Signal", "Reception / transduction"),
  ("Treatment logic", "Replace insulin", "Improve the response: exercise, diet, metformin")],
 "High glucose <b>and</b> high insulin together points to type 2."),
("4.4", "Gain-of-function mutation", "Loss-of-function mutation",
 ["Both change the structure of a pathway component", "Both alter everything downstream", "Both can cause disease, including cancer"],
 [("Component", "Stuck ON or overactive", "Stuck OFF or missing"),
  ("Response without signal", "Yes", "No"),
  ("Response with signal", "Excessive", "Absent or reduced"),
  ("Usually dominant?", "Yes: one altered copy is enough", "Often recessive: both copies lost"),
  ("Example", "Ras that cannot hydrolyze GTP", "Receptor that cannot bind its ligand")],
 "State <b>ON or OFF</b> first, then trace the effect downstream."),
("4.5", "Negative feedback", "Positive feedback",
 ["Both are feedback loops: the output affects the process that made it", "Both use receptors, control centers and effectors", "Both often use hormones and signal transduction"],
 [("Response vs stimulus", "Opposes the stimulus", "Amplifies the stimulus"),
  ("Set point", "Returns toward it", "Moves away from it"),
  ("Homeostasis", "Maintains it", "Does not maintain it"),
  ("Ends", "Continuous", "At an endpoint (e.g., birth)"),
  ("Examples", "Blood glucose, body temperature, ABA", "Labor (oxytocin), ripening (ethylene), clotting")],
 "&ldquo;Negative&rdquo; and &ldquo;positive&rdquo; describe <b>direction</b>, not whether the loop is helpful."),
("4.5", "Insulin", "Glucagon",
 ["Both are protein hormones made by the pancreatic islets", "Both travel in the blood (endocrine signaling)", "Both act through negative feedback to keep blood glucose near the set point"],
 [("Made by", "&beta; cells", "&alpha; cells"),
  ("Released when glucose is", "High (after a meal)", "Low (fasting, exercise)"),
  ("Main targets", "Muscle, fat and liver cells", "Liver cells"),
  ("Effect", "Glucose uptake; glycogen synthesis", "Glycogen breakdown; glucose release"),
  ("Receptor", "Receptor tyrosine kinase", "G protein-coupled receptor")],
 "Insulin and glucagon are <b>antagonistic</b> hormones, each part of its own negative feedback loop."),
("4.6", "Chromatin, chromosome and sister chromatid", "",
 ["All are made of DNA and proteins (mainly histones)", "All carry the cell&rsquo;s genetic information", "They are the same DNA at different stages of packing and copying"],
 [("Chromatin", "Long, thin DNA&ndash;protein fibers", "Interphase; not individually visible"),
  ("Chromosome", "One DNA molecule (or two joined sister chromatids)", "Visible when condensed during mitosis"),
  ("Sister chromatid", "One of two identical copies joined at the centromere", "After S phase until anaphase")],
 "Count <b>centromeres</b> to count chromosomes; chromatids double in S phase but chromosome number does not."),
("4.6", "Cytokinesis in animal cells", "Cytokinesis in plant cells",
 ["Both divide the cytoplasm after mitosis", "Both produce two daughter cells with identical nuclei", "Both begin in late anaphase or telophase"],
 [("Structure formed", "Cleavage furrow", "Cell plate"),
  ("Made by", "Contractile ring of actin and myosin", "Golgi-derived vesicles that fuse"),
  ("Direction", "Pinches inward from the outside", "Grows outward from the center"),
  ("Why", "No cell wall, so the membrane can pinch", "Rigid wall prevents pinching"),
  ("End result", "Two separate membranes", "New cell wall between the cells")],
 "If vesicles cannot reach the middle of a plant cell, the result is a <b>binucleate</b> cell."),
("4.7", "Cyclin", "Cyclin-dependent kinase (Cdk)",
 ["Both are proteins of the cell-cycle control system", "Together they form MPF and other cyclin&ndash;Cdk complexes", "Both are needed to pass checkpoints"],
 [("Role", "Regulatory protein that activates Cdk", "Kinase that phosphorylates target proteins"),
  ("Concentration", "Rises and falls each cycle", "Roughly constant"),
  ("Activity", "Not an enzyme itself", "Active only when bound to cyclin"),
  ("Fate in anaphase", "Degraded", "Recycled"),
  ("If it cannot be degraded / made", "Cell stuck in M / stuck in G<sub>2</sub>", "No phosphorylation; cycle stalls")],
 "&ldquo;<b>Cyclin cycles, Cdk is constant.</b>&rdquo; Cdk activity follows cyclin concentration."),
("4.7", "Proto-oncogene", "Tumor-suppressor gene",
 ["Both are normal genes that regulate the cell cycle", "Mutations in either can contribute to cancer", "Both encode proteins in signaling or checkpoint pathways"],
 [("Normal role", "Promotes division (accelerator)", "Inhibits division, repairs DNA, triggers apoptosis (brakes)"),
  ("Cancer-causing change", "Gain of function &rarr; oncogene", "Loss of function"),
  ("Copies that must mutate", "Usually one", "Usually both"),
  ("Examples", "<i>RAS</i>, <i>HER2</i>, growth-factor genes", "<i>TP53</i> (p53), <i>RB</i>"),
  ("Analogy", "Stuck accelerator", "Failed brakes")],
 "Cancer usually needs <b>several</b> mutations, in both kinds of genes."),
]

def card(t):
    topic, a, b, sims, rows, tip = t
    if b:
        title = f"{a} <span class='cmp-vs'>vs</span> {b}"
        head = f"<thead><tr><th>Feature</th><th>{a}</th><th>{b}</th></tr></thead>"
    else:
        title = a
        head = "<thead><tr><th>Term</th><th>What it is</th><th>When you see it</th></tr></thead>"
    body = "".join(f"<tr><td>{f}</td><td>{x}</td><td>{y}</td></tr>" for f, x, y in rows)
    sim = "".join(f"<li>{s}</li>" for s in sims)
    return (f'<div class="cmp"><h3><span class="cmp-topic">{topic}</span> {title}</h3>'
            f'<div class="box big"><div class="label">Similarities</div><ul>{sim}</ul></div>'
            f'<table class="cmp-t">{head}<tbody>{body}</tbody></table>'
            f'<div class="box tip"><div class="label">AP Exam Tip</div><p>{tip}</p></div></div>')

INTRO = '''<section class="topic">
  <div class="eyebrow">Review &middot; Part 2</div>
  <h1>Similarities and Differences</h1>
  <p>AP questions often ask you to <b>compare</b> two structures, molecules or processes. A full-credit comparison states at least one similarity <i>and</i> one difference, using the same feature for both items (for example, &ldquo;GPCRs activate a G protein, <b>whereas</b> RTKs phosphorylate themselves&rdquo;).</p>
  <div class="box tip"><div class="label">How to Use These Pages</div>
    <ol><li>Cover the table and list as many differences as you can.</li><li>Check, then write one exam-style sentence using &ldquo;whereas&rdquo; or &ldquo;but&rdquo;.</li><li>Use the Exam Tip to see how the comparison is usually tested.</li></ol></div>
'''

if __name__ == "__main__":
    OUT.write_text(INTRO + "\n".join(card(t) for t in C) + "\n</section>\n")
    print("wrote", OUT, len(C))
