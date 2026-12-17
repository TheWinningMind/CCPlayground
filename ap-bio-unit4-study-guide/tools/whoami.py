"""Generate the Who Am I? vocabulary challenge (175 clues) and its answer key.

Writes: img/wai/*.jpg (figures with letter labels), src/42-review-whoami.html, src/94-whoami-answers.html
Run: python3 tools/whoami.py
"""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("lf", ROOT / "tools" / "label_figs.py")
lf = importlib.util.module_from_spec(spec); spec.loader.exec_module(lf)
WAI = ROOT / "img" / "wai"
T1, T2 = lf.T1, lf.T2
B1, B2 = lf.B1, lf.B2

def L(letter, x, y, pt):
    return (letter, x, y, pt, "b")

FIGS = {
 "A": ("A04_Synaptic_Signaling.png", dict(top=150, bottom=150, labels=lambda h: [
    L("A", 300, T1, (300, 300)), L("B", 870, T1, (870, 290)), L("C", 1440, T1, (1440, 330)),
    L("D", 1385, B1(h), (1385, 345)), L("E", 1515, B2(h), (1515, 555)), L("F", 1900, B1(h), (1900, 300))]),
    "Figure for Section A: a chemical synapse."),
 "B": ("A13_cAMP_Second_Messenger.png", dict(top=150, bottom=150, labels=lambda h: [
    L("A", 110, T1, (110, 60)), L("B", 230, T2, (230, 180)), L("D", 800, T1, (800, 150)), L("G", 1500, T1, (1500, 330)),
    L("C", 330, B1(h), (330, 400)), L("E", 560, B1(h), (560, 465)), L("F", 1000, B1(h), (1000, 560)), L("H", 1540, B1(h), (1540, 640))]),
    "Figure for Section B: a G protein-coupled receptor pathway."),
 "C": ("A16_Cytoplasmic_vs_Nuclear_Responses.png", dict(top=150, bottom=150, labels=lambda h: [
    L("A", 150, T1, (150, 180)), L("B", 470, T1, (470, 330)), L("D", 1110, T1, (1110, 150)),
    L("C", 720, B1(h), (720, 550)), L("E", 1210, B1(h), (1210, 380)), L("F", 1630, B1(h), (1630, 470)), L("G", 1750, B2(h), (1750, 650)), L("H", 1980, B1(h), (1980, 620))]),
    "Figure for Section C: two kinds of response to a signal."),
 "D": ("B03_Drugs_That_Act_on_Signaling.png", dict(top=150, bottom=150, labels=lambda h: [
    L("B", 500, T1, (500, 85)), L("D", 1080, T1, (1080, 160)), L("F", 1600, T1, (1600, 270)),
    L("A", 330, B1(h), (330, 400)), L("C", 960, B1(h), (960, 300)), L("E", 1000, B2(h), (1000, 480)), L("G", 1500, B1(h), (1500, 345)), L("H", 1800, B1(h), (1800, 470))]),
    "Figure for Section D: three ways drugs act on signaling."),
 "E": ("C03_Positive_Feedback_Childbirth.png", dict(top=150, bottom=100, labels=lambda h: [
    L("A", 330, T1, (330, 600)), L("B", 1050, T1, (1050, 120)), L("C", 1715, T1, (1715, 400)),
    L("E", 1210, T2, (1210, 460)), L("D", 1300, B1(h), (1300, 640))]),
    "Figure for Section E: a feedback loop during childbirth."),
 "F": ("C08_Mitotic_Spindle_at_Metaphase.png", dict(top=150, bottom=150, labels=lambda h: [
    L("B", 520, T1, (520, 250)), L("E", 1062, T1, (1062, 95)), L("F", 1835, T1, (1835, 360)),
    L("A", 585, B1(h), (585, 370)), L("C", 850, B1(h), (850, 300)), L("D", 1150, B1(h), (1150, 520))]),
    "Figure for Section F: an animal cell in metaphase."),
 "G": ("C13_MPF_Cyclin_Cdk_Mechanism.png", dict(top=150, bottom=150, labels=lambda h: [
    L("A", 270, T1, (270, 170)), L("B", 690, T1, (690, 70)), L("C", 1320, T1, (1320, 130)), L("D", 1700, T1, (1700, 180)),
    L("E", 780, B1(h), (780, 500)), L("F", 1250, B1(h), (1250, 500))]),
    "Figure for Section G: how cyclin and Cdk drive the cycle."),
}

S = [
("A", "Topic 4.1 &middot; Cell Communication", [
 ("I am a channel made of connexin proteins that directly joins the cytoplasm of two adjacent animal cells. What am I?", "Gap junction"),
 ("I am a channel through plant cell walls, lined with plasma membrane, that links the cytoplasm of neighboring plant cells. What am I?", "Plasmodesma (plural: plasmodesmata)"),
 ("I am any molecule that binds specifically to a receptor and triggers a response. What am I?", "Ligand (signaling molecule)"),
 ("I am a protein with a binding site shaped to fit one particular signal. Without me, a cell ignores that signal. What am I?", "Receptor"),
 ("I am any cell that has the receptor for a particular signal and therefore responds to it. What am I?", "Target cell"),
 ("I am the type of signaling in which a secreted molecule acts only on cells near the cell that released it. What am I?", "Paracrine (local) signaling"),
 ("I am a secreted molecule, such as a growth factor, that travels only a short distance to act on nearby cells. What am I?", "Local regulator"),
 ("I am a long-distance chemical signal secreted into the blood by an endocrine cell. What am I?", "Hormone"),
 ("I am the type of signaling in which a chemical travels through the circulatory system to distant target cells. What am I?", "Endocrine (long-distance) signaling"),
 ("I am molecule D, released from the axon terminal to cross to the next cell. What am I?", "Neurotransmitter"),
 ("I am the process by which bacteria sense their population density and switch on genes together. What am I?", "Quorum sensing"),
 ("I am the small molecule bacteria release during quorum sensing; my concentration rises as the population grows. What am I?", "Autoinducer"),
 ("I am the marine bacterium that glows inside the light organ of the Hawaiian bobtail squid, but only when my population is dense. Who am I?", "<i>Vibrio fischeri</i>"),
 ("I am the communication method in which membrane-bound molecules on one cell bind receptors on a cell it is touching. What am I?", "Cell&ndash;cell recognition"),
 ("I am the protein on an antigen-presenting cell that displays a fragment of a pathogen to a T cell. What am I?", "MHC protein"),
 ("I am the protein hormone made by pancreatic &beta; cells that lowers blood glucose. Who am I?", "Insulin"),
 ("I am the gaseous plant hormone that spreads from a ripe fruit to the fruit around it. Who am I?", "Ethylene"),
 ("I am a chemical released by one region of an embryo that forms a concentration gradient and tells cells their position. What am I?", "Morphogen"),
 ("I am the property of a receptor that lets it bind only one ligand, or a few closely related ones. What am I?", "Specificity"),
 ("I am structure A, carrying an electrical signal toward the terminal. What am I?", "Axon of the presynaptic neuron"),
 ("I am structure B, a membrane sac filled with neurotransmitter. What am I?", "Synaptic vesicle"),
 ("I am gap C, the narrow space that neurotransmitter diffuses across. What am I?", "Synaptic cleft"),
 ("I am structure E, a receptor that opens to let ions flow when neurotransmitter binds. What am I?", "Ligand-gated ion channel"),
 ("I am cell F, the cell that receives the signal. What am I?", "Postsynaptic cell"),
 ("I am the electrical signal that travels along an axon and triggers neurotransmitter release. What am I?", "Action potential"),
]),
("B", "Topic 4.2 &middot; Introduction to Signal Transduction", [
 ("I am the series of steps that links a signal at the cell surface to a specific response inside the cell. What am I?", "Signal transduction pathway"),
 ("I am the first stage of cell signaling, when a ligand binds its receptor. Which stage am I?", "Reception"),
 ("I am the second stage of cell signaling, when relay molecules carry the signal into the cell. Which stage am I?", "Transduction"),
 ("I am the third stage of cell signaling, such as activating an enzyme or changing gene expression. Which stage am I?", "(Cellular) response"),
 ("I am the change in a receptor&rsquo;s three-dimensional shape when its ligand binds. What am I?", "Conformational change"),
 ("I am molecule A. I bind the outside of the receptor and never enter the cell. What is my role?", "First messenger (the ligand, e.g., epinephrine)"),
 ("I am receptor B; my single polypeptide crosses the membrane seven times. What am I?", "G protein-coupled receptor (GPCR)"),
 ("I am protein C. I am OFF when I hold GDP and ON when I hold GTP. What am I?", "G protein"),
 ("I am the nucleotide that switches a G protein ON when it binds. What am I?", "GTP"),
 ("I am enzyme D, a membrane enzyme that converts ATP into a ring-shaped messenger. What am I?", "Adenylyl cyclase"),
 ("I am molecule E, the substrate that enzyme D converts. What am I?", "ATP"),
 ("I am molecule F, a small water-soluble messenger that spreads through the cytosol. What am I?", "Cyclic AMP (cAMP), a second messenger"),
 ("I am enzyme G, which is activated when molecule F binds me. What am I?", "Protein kinase A (PKA)"),
 ("I am enzyme H, which converts cAMP to AMP and helps switch the signal off. What am I?", "Phosphodiesterase (PDE)"),
 ("I am the amino acid on the tails of RTKs that receives phosphate groups when the receptor is activated. What am I?", "Tyrosine"),
 ("I am the pairing of two receptor monomers into one unit after ligand binding. What process am I?", "Dimerization"),
 ("I am the process in which the two halves of an activated RTK add phosphate groups to each other. What am I?", "Autophosphorylation (cross-phosphorylation)"),
 ("I am the neurotransmitter that binds ligand-gated Na<sup>+</sup> channels on skeletal muscle cells at the neuromuscular junction. Who am I?", "Acetylcholine"),
 ("I am a receptor in the cytoplasm or nucleus that binds hormones able to cross the plasma membrane. What am I?", "Intracellular receptor"),
 ("I am a hydrophobic hormone made from cholesterol, such as testosterone, that diffuses through the phospholipid bilayer. What am I?", "Steroid hormone"),
 ("I am an enzyme that transfers a phosphate group from ATP to another protein. What am I?", "Protein kinase"),
 ("I am an enzyme that removes phosphate groups from proteins, helping switch a pathway off. What am I?", "Protein phosphatase"),
 ("I am the enzyme activity of a G protein that hydrolyzes GTP to GDP and switches it off. What am I?", "GTPase activity"),
 ("I am the second messenger that opens calcium channels in the ER membrane. What am I?", "IP<sub>3</sub> (inositol trisphosphate)"),
 ("I am the effect by which one hormone molecule leads to millions of product molecules. What am I?", "Amplification"),
]),
("C", "Topic 4.3 &middot; Signal Transduction", [
 ("I am the hormone from the adrenal medulla that makes liver cells break down glycogen during &ldquo;fight or flight.&rdquo; Who am I?", "Epinephrine (adrenaline)"),
 ("I am A, the branched polysaccharide that stores glucose in liver and muscle cells. What am I?", "Glycogen"),
 ("I am B, the enzyme activated at the end of the epinephrine pathway that breaks glycogen down. What am I?", "Glycogen phosphorylase"),
 ("I am C, the molecule released as glycogen is broken down. What am I?", "Glucose-1-phosphate"),
 ("I am the type of response that changes the activity of proteins already in the cell, within seconds. What am I?", "Cytoplasmic response"),
 ("I am the type of response that changes which genes are transcribed. What am I?", "Nuclear response (change in gene expression)"),
 ("I am receptor D. When a growth factor binds, I pair with a second copy of myself and phosphorylate my partner&rsquo;s tyrosines. What am I?", "Receptor tyrosine kinase (RTK)"),
 ("I am E, the series of relay proteins that carries the signal from the receptor toward the nucleus. What am I?", "Phosphorylation (kinase) cascade"),
 ("I am F, a protein that binds DNA and switches specific genes on or off. What am I?", "Transcription factor"),
 ("I am G, the organelle where transcription happens. What am I?", "Nucleus"),
 ("I am H, the molecule made when an activated gene is transcribed. What am I?", "mRNA"),
 ("I am a protein that stimulates nearby cells to grow and divide; PDGF and EGF are examples. What am I?", "Growth factor"),
 ("I am programmed, orderly cell death in which the cell shrinks and breaks into membrane-bound pieces. What am I?", "Apoptosis"),
 ("I am the membrane-enclosed fragments that a cell breaks into during apoptosis. What am I?", "Apoptotic bodies"),
 ("I am the protein-cutting enzymes activated during apoptosis. What am I?", "Caspases"),
 ("I am the tiny nematode in which exactly 131 cells die by apoptosis during development. Who am I?", "<i>Caenorhabditis elegans</i>"),
 ("I am the gene on the Y chromosome whose protein triggers the development of testes. What am I?", "<i>SRY</i>"),
 ("I am the way the sex of many turtles is set by the temperature at which their eggs develop. What am I?", "Temperature-dependent sex determination"),
 ("I am the set of observable traits that can change when signaling alters gene expression. What am I?", "Phenotype"),
 ("I am the scientist who discovered cAMP and proposed the reception, transduction and response model. Who am I?", "Earl W. Sutherland Jr."),
 ("I am the yeast species whose a and &alpha; mating types signal to each other through GPCRs. Who am I?", "<i>Saccharomyces cerevisiae</i>"),
 ("I am the signal one yeast cell releases to attract a cell of the opposite mating type. What am I?", "Mating factor"),
 ("I am the shared origin suggested by the very similar signaling proteins found in yeast and humans. What am I?", "A common ancestor (conservation through evolution)"),
 ("I am the idea that a cell&rsquo;s response depends on its own set of receptor, relay and response proteins. What am I?", "Specificity of cell signaling"),
 ("I am what happens when two signaling pathways share components and affect each other. What am I?", "Cross-talk"),
]),
("D", "Topic 4.4 &middot; Changes in Signal Transduction Pathways", [
 ("I am a mutation that leaves a pathway component stuck ON. What am I?", "Gain-of-function mutation"),
 ("I am a mutation that leaves a pathway component stuck OFF. What am I?", "Loss-of-function mutation"),
 ("I am the part of a pathway that comes after a changed component, the only part the change affects. Where am I?", "Downstream"),
 ("I am a small G protein that relays growth-factor signals. My mutant form stays bound to GTP and drives cancer. Who am I?", "Ras"),
 ("I am a normal gene that promotes cell division but can mutate into a cancer-causing form. What am I?", "Proto-oncogene"),
 ("I am the mutated, overactive form of a proto-oncogene. What am I?", "Oncogene"),
 ("I am a drug that binds a receptor and activates it, mimicking the natural ligand. What am I?", "Agonist"),
 ("I am a molecule that binds a receptor without activating it, blocking the natural ligand. What am I?", "Antagonist"),
 ("I am receptor A, the epinephrine receptor on heart-muscle cells. What am I?", "&beta;-adrenergic receptor (a GPCR)"),
 ("I am drug B. I occupy receptor A&rsquo;s binding site so epinephrine cannot bind, lowering heart rate. What am I?", "Beta-blocker (e.g., propranolol)"),
 ("I am enzyme C, which breaks down the second messenger cGMP. What am I?", "PDE5 (phosphodiesterase 5)"),
 ("I am drug D, which inhibits enzyme C so cGMP stays high. What am I?", "Sildenafil"),
 ("I am cell E, which relaxes when cGMP stays high. What am I?", "Smooth muscle cell"),
 ("I am protein F; some antidepressants block me so serotonin stays in the synapse. What am I?", "Serotonin reuptake transporter"),
 ("I am the class of antidepressant drugs that block protein F. What am I?", "SSRIs (selective serotonin reuptake inhibitors)"),
 ("I am G, a neurotransmitter released into the synaptic cleft whose low levels are linked to depression. Who am I?", "Serotonin"),
 ("I am H, the proteins on the postsynaptic membrane that molecule G binds. What am I?", "Serotonin receptors"),
 ("I am the bacterial toxin that locks a G protein ON in intestinal cells, causing massive loss of chloride and water. What am I?", "Cholera toxin"),
 ("I am the simple treatment of water, salts and glucose that saves the lives of cholera patients. What am I?", "Oral rehydration solution"),
 ("I am a toxin that prevents acetylcholine release from motor neurons, causing paralysis. What am I?", "Botulinum toxin"),
 ("I am the form of diabetes caused by autoimmune destruction of pancreatic &beta; cells. What am I?", "Type 1 diabetes"),
 ("I am the form of diabetes in which target cells respond poorly to insulin. What am I?", "Type 2 diabetes (insulin resistance)"),
 ("I am the glucose transporter that insulin signaling sends to the plasma membrane of muscle and fat cells. What am I?", "GLUT4"),
 ("I am the drug that blocks the always-active BCR-ABL kinase in chronic myeloid leukemia. What am I?", "Imatinib (Gleevec)"),
 ("I am the condition in which an XY person has normal testosterone levels but a defective androgen receptor. What am I?", "Androgen insensitivity syndrome"),
]),
("E", "Topic 4.5 &middot; Feedback", [
 ("I am the maintenance of a relatively stable internal environment. What am I?", "Homeostasis"),
 ("I am the target value a variable is kept near, such as 37&deg;C for human body temperature. What am I?", "Set point"),
 ("I am a feedback loop in which the response opposes the stimulus. What am I?", "Negative feedback"),
 ("I am a feedback loop in which the response amplifies the stimulus. What am I?", "Positive feedback"),
 ("I am the brain region that acts as the body&rsquo;s thermostat. What am I?", "Hypothalamus"),
 ("I am the muscle or gland that carries out the response in a feedback loop. What am I?", "Effector"),
 ("I am the hormone released by pancreatic &alpha; cells when blood glucose is low. Who am I?", "Glucagon"),
 ("I am the pancreatic cells that secrete insulin. What am I?", "&beta; (beta) cells"),
 ("I am the clusters of endocrine cells in the pancreas. What am I?", "Pancreatic islets (islets of Langerhans)"),
 ("I am the breakdown of glycogen in the liver to release glucose. What process am I?", "Glycogenolysis (glycogen breakdown)"),
 ("I am the widening of blood vessels in the skin to release heat. What am I?", "Vasodilation"),
 ("I am the narrowing of blood vessels in the skin to conserve heat. What am I?", "Vasoconstriction"),
 ("I am the rapid skeletal-muscle contractions that generate heat when you are cold. What am I?", "Shivering"),
 ("I am A, pressing on the cervix to start the feedback loop. What am I?", "The baby&rsquo;s head (stretching the cervix)"),
 ("I am B, carrying impulses from the stretched cervix to the brain. What am I?", "Sensory nerve (neurons)"),
 ("I am C, the gland that releases the hormone of this loop into the blood. What am I?", "Posterior pituitary"),
 ("I am D, the hormone carried in the blood that strengthens uterine contractions. Who am I?", "Oxytocin"),
 ("I am E, the tissue that contracts more strongly with each turn of the loop. What am I?", "Uterine smooth muscle"),
 ("I am the event that ends the positive feedback loop of labor. What am I?", "Birth (delivery of the baby)"),
 ("I am the hormone that stimulates milk production during breastfeeding. Who am I?", "Prolactin"),
 ("I am the plant hormone that triggers stomata to close during drought. Who am I?", "Abscisic acid (ABA)"),
 ("I am the pair of cells that lose turgor to close a stoma. What am I?", "Guard cells"),
 ("I am the term for two hormones with opposite effects, such as insulin and glucagon. What am I?", "Antagonistic hormones"),
 ("I am the hormone that increases water reabsorption in the kidneys when blood is too concentrated. Who am I?", "ADH (antidiuretic hormone)"),
 ("I am the physiologist who coined the word &ldquo;homeostasis.&rdquo; Who am I?", "Walter Cannon"),
]),
("F", "Topic 4.6 &middot; The Cell Cycle", [
 ("I am the ordered series of events from a cell&rsquo;s formation to its own division. What am I?", "Cell cycle"),
 ("I am the longest part of the cell cycle, made up of G<sub>1</sub>, S and G<sub>2</sub>. What am I?", "Interphase"),
 ("I am the phase in which DNA is replicated. Which phase am I?", "S phase"),
 ("I am the gap phase in which a new cell grows and carries out its normal functions. Which phase am I?", "G<sub>1</sub>"),
 ("I am the gap phase in which a cell makes proteins needed for mitosis. Which phase am I?", "G<sub>2</sub>"),
 ("I am the nondividing state of most neurons and heart-muscle cells. What am I?", "G<sub>0</sub>"),
 ("I am DNA wound around histone proteins, loosely packed during interphase. What am I?", "Chromatin"),
 ("I am one of the two identical copies of a replicated chromosome. What am I?", "Sister chromatid"),
 ("I am the narrow region where sister chromatids are most tightly joined. What am I?", "Centromere"),
 ("I am the ring-shaped proteins that hold sister chromatids together until anaphase. What am I?", "Cohesins"),
 ("I am structure A, the microtubule-organizing center at each spindle pole of an animal cell. What am I?", "Centrosome"),
 ("I am structure B, the short microtubules that radiate from a centrosome. What am I?", "Aster"),
 ("I am C, the microtubules attached to the chromosomes. What am I?", "Kinetochore microtubules"),
 ("I am D, microtubules from opposite poles that overlap and lengthen the cell. What am I?", "Nonkinetochore (polar) microtubules"),
 ("I am E, the imaginary plane where the chromosomes line up. What am I?", "Metaphase plate"),
 ("I am F, the protein structure at the centromere where spindle microtubules attach (enlarged). What am I?", "Kinetochore"),
 ("I am the stage in which chromatin condenses and the spindle begins to form. Which stage am I?", "Prophase"),
 ("I am the stage in which the nuclear envelope fragments and microtubules attach to kinetochores. Which stage am I?", "Prometaphase"),
 ("I am the stage in which sister chromatids separate and move to opposite poles. Which stage am I?", "Anaphase"),
 ("I am the stage in which nuclear envelopes re-form around the two sets of chromosomes. Which stage am I?", "Telophase"),
 ("I am the division of the cytoplasm. What am I?", "Cytokinesis"),
 ("I am the groove that pinches an animal cell in two. What am I?", "Cleavage furrow"),
 ("I am the structure built from Golgi vesicles that divides a plant cell. What am I?", "Cell plate"),
 ("I am the fraction of cells in a sample that are in mitosis. What am I?", "Mitotic index"),
 ("I am the German biologist who described chromosome movement and named mitosis in 1882. Who am I?", "Walther Flemming"),
]),
("G", "Topic 4.7 &middot; Regulation of the Cell Cycle", [
 ("I am a control point where stop and go-ahead signals regulate the cell cycle. What am I?", "Checkpoint"),
 ("I am the checkpoint that checks cell size, nutrients, growth factors and DNA damage. Which am I?", "G<sub>1</sub> checkpoint"),
 ("I am the checkpoint that checks that DNA replication is complete and correct. Which am I?", "G<sub>2</sub> checkpoint"),
 ("I am the checkpoint that delays anaphase until every chromosome is attached to both poles. Which am I?", "M (spindle) checkpoint"),
 ("I am A, a kinase whose amount stays constant but who is active only with my partner. What am I?", "Cdk (cyclin-dependent kinase)"),
 ("I am B, a protein whose concentration rises and falls during the cycle. What am I?", "Cyclin"),
 ("I am C, the cyclin&ndash;Cdk complex that triggers entry into mitosis. What am I?", "MPF (maturation- or M-phase-promoting factor)"),
 ("I am D; MPF phosphorylates my proteins so that I break apart at the start of mitosis. What am I?", "Nuclear envelope (nuclear lamina)"),
 ("I am E, the fate of cyclin during anaphase. What process am I?", "Cyclin degradation"),
 ("I am F, the microtubule structure pulling sister chromatids apart while cyclin is being destroyed. What am I?", "Mitotic spindle"),
 ("I am the growth factor released by platelets that makes fibroblasts divide. What am I?", "PDGF (platelet-derived growth factor)"),
 ("I am the property of normal cells that stop dividing when they become crowded. What am I?", "Density-dependent inhibition"),
 ("I am the requirement that most animal cells be attached to a surface in order to divide. What am I?", "Anchorage dependence"),
 ("I am the &ldquo;guardian of the genome,&rdquo; a protein that halts the cycle when DNA is damaged. Who am I?", "p53"),
 ("I am a tumor-suppressor protein that blocks entry into S phase until I am phosphorylated. Who am I?", "Rb (retinoblastoma protein)"),
 ("I am a gene whose normal product inhibits division; both copies usually must be lost before cancer develops. What am I?", "Tumor-suppressor gene"),
 ("I am a tumor that stays at its original site. What am I?", "Benign tumor"),
 ("I am a tumor that invades surrounding tissue. What am I?", "Malignant tumor"),
 ("I am the spread of cancer cells through the blood or lymph to distant parts of the body. What am I?", "Metastasis"),
 ("I am the scientists who fused cells at different stages to show that cytoplasmic signals control the cycle. Who are we?", "Potu Rao and Robert Johnson"),
 ("I am the scientist who discovered cyclins in sea urchin embryos. Who am I?", "Tim Hunt"),
 ("I am the human cell line, taken in 1951 from Henrietta Lacks, that divides indefinitely in culture. What am I?", "HeLa cells"),
 ("I am a cancer drug that freezes microtubules so cells cannot pass the M checkpoint. What am I?", "Taxol (paclitaxel)"),
 ("I am the condition of having an abnormal number of chromosomes, which the M checkpoint helps prevent. What am I?", "Aneuploidy"),
 ("I am the large mammal with about 20 copies of the p53 gene that rarely gets cancer. What am I?", "Elephant"),
]),
]

def build_figs():
    WAI.mkdir(parents=True, exist_ok=True)
    lf.OUT = WAI
    for key, (name, spec, _) in FIGS.items():
        lf.render(name, spec)
        (WAI / (Path(name).stem + ".jpg")).rename(WAI / f"wai_{key}.jpg")

def html():
    out = ['''<section class="topic">
  <div class="eyebrow">Review &middot; Part 3</div>
  <h1>Who Am I? Vocabulary Challenge</h1>
  <p>Precise vocabulary earns points on the AP Biology Exam. Each clue describes a term, molecule, structure, process or scientist from Unit 4. Write the term that best fits each clue. Clues that mention a letter refer to the figure at the start of that section. Answers are in the Answers section at the back of the book.</p>
  <div class="box tip"><div class="label">How to Use This Section</div><p>Work one section at a time. Mark any clue you had to guess, then reread that part of the notes before checking the answers. Return to the marked clues a few days later.</p></div>''']
    n = 0
    for key, title, clues in S:
        out.append(f'<h2 class="wai-sec">Section {key} &middot; {title}</h2>')
        out.append(f'<figure><img src="img/wai/wai_{key}.jpg" alt=""><figcaption>{FIGS[key][2]}</figcaption></figure>')
        for c, _ in clues:
            n += 1
            out.append(f'<p class="wq"><b class="n">{n}.</b> {c} <span class="blank"></span></p>')
    out.append("</section>")
    ans = ['<section class="topic ans">\n  <div class="eyebrow">Answers</div>\n  <h1>Answers: Who Am I?</h1>']
    n = 0
    for key, title, clues in S:
        ans.append(f'<h3>Section {key} &middot; {title}</h3><div class="cols small">')
        for _, a in clues:
            n += 1
            ans.append(f'<p class="wa"><b>{n}.</b> {a}</p>')
        ans.append("</div>")
    ans.append("</section>")
    (ROOT / "src" / "42-review-whoami.html").write_text("\n".join(out) + "\n")
    (ROOT / "src" / "94-whoami-answers.html").write_text("\n".join(ans) + "\n")
    return n

if __name__ == "__main__":
    build_figs()
    print("clues:", html())
