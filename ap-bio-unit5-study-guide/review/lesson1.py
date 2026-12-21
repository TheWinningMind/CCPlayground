LESSON = 1
TOPICS = "5.1 &amp; 5.2"
TITLE = "Meiosis and Genetic Diversity"

CAN = [
    "Explain how meiosis halves the chromosome number (2n &rarr; n) and why fertilization restores it.",
    "Describe what happens to chromosomes in each phase of meiosis I and meiosis II.",
    "Tell homologous chromosomes apart from sister chromatids in a diagram.",
    "Count chromosomes, chromatids and relative DNA content at any stage of meiosis.",
    "Compare mitosis and meiosis: their similarities as well as their differences.",
    "Explain how crossing over, independent assortment and random fertilization create genetic variation.",
    "Calculate gamete combinations (2<sup>n</sup>) and zygote combinations ((2<sup>n</sup>)<sup>2</sup>).",
    "Connect meiotic variation to natural selection and evolution.",
]

CHEAT = [
("Core vocabulary", """<ul>
<li><b>Gene</b>: a DNA segment coding for a product. <b>Locus</b>: its position on a chromosome. <b>Allele</b>: one version of a gene.</li>
<li><b>Homologous chromosomes</b>: a pair, one from each parent. They have the same genes in the same order but may carry different alleles.</li>
<li><b>Sister chromatids</b>: two identical copies of one chromosome made in S phase, joined at the centromere.</li>
<li><b>Diploid (2n)</b>: two sets of chromosomes. <b>Haploid (n)</b>: one set. Humans: 2n = 46, n = 23.</li>
<li><b>Synapsis</b>: homologs pair up and form a <b>tetrad</b> (4 chromatids). A <b>chiasma</b> is the site where crossing over happened.</li></ul>"""),
("Why meiosis?", """<ul><li>It halves the chromosome number (2n &rarr; n) so that <b>fertilization</b> (n + n) restores 2n in the zygote.</li>
<li>It produces <b>genetically unique</b> gametes: raw material for <b>natural selection</b>. Meiosis is conserved across eukaryotes, which is evidence of <b>common ancestry</b>.</li>
<li>Meiosis is one DNA replication (S phase) followed by <b>two divisions</b>, giving <b>4 haploid cells</b>.</li></ul>"""),
("Meiosis I: reductional (homologs separate)", """<ul>
<li><b>Prophase I</b>: synapsis, tetrads form; <b>crossing over</b> between non-sister chromatids.</li>
<li><b>Metaphase I</b>: <b>pairs</b> line up at the plate; the orientation of each pair is random (<b>independent assortment</b>).</li>
<li><b>Anaphase I</b>: <b>homologs</b> move to opposite poles; sisters stay joined.</li>
<li><b>Telophase I + cytokinesis</b>: 2 cells, each <b>haploid</b>, each chromosome still with 2 chromatids.</li></ul>"""),
("Meiosis II: equational (sisters separate)", """<ul><li>There is <b>no S phase</b> before meiosis II.</li>
<li><b>Metaphase II</b>: single chromosomes line up in single file.</li>
<li><b>Anaphase II</b>: <b>sister chromatids</b> separate.</li>
<li>Result: <b>4 haploid cells</b>, each chromosome with one chromatid, all genetically different.</li></ul>"""),
("Counting rules (human cell, 2n = 46)", """<table class="cs-t"><tr><th>Stage</th><th>Chromosomes</th><th>Chromatids</th><th>DNA</th></tr>
<tr><td>G1</td><td>46</td><td>46</td><td>2C</td></tr><tr><td>G2 / prophase I</td><td>46</td><td>92</td><td>4C</td></tr>
<tr><td>After telophase I (per cell)</td><td>23</td><td>46</td><td>2C</td></tr><tr><td>Gamete</td><td>23</td><td>23</td><td>1C</td></tr></table>
<p class="cs-n">Count chromosomes by counting <b>centromeres</b>.</p>"""),
("Three sources of variation", """<ol><li><b>Crossing over</b> (prophase I): non-sister chromatids exchange segments and produce <b>recombinant</b> chromatids.</li>
<li><b>Independent assortment</b> (metaphase I): each pair orients randomly, giving 2<sup>n</sup> combinations. Humans: 2<sup>23</sup> &asymp; 8.4 million.</li>
<li><b>Random fertilization</b>: any sperm &times; any egg. Humans: (2<sup>23</sup>)<sup>2</sup> &asymp; 70 trillion zygotes, before counting crossing over.</li></ol>"""),
("Formulas to memorize", """<ul><li>Gamete combinations = <b>2<sup>n</sup></b> (n = haploid number)</li>
<li>Zygote combinations from two parents = <b>2<sup>n</sup> &times; 2<sup>n</sup></b></li>
<li>Chromatids after S phase = <b>2 &times; chromosomes</b></li>
<li>Gamete types from a genotype = <b>2<sup>h</sup></b> (h = number of heterozygous unlinked genes)</li></ul>"""),
("Mnemonics", """<ul><li><b>PMAT twice</b>: Prophase, Metaphase, Anaphase, Telophase, in I then II.</li>
<li><b>&ldquo;I splits the Inlaws, II splits the twins&rdquo;</b>: meiosis I separates homologs (one from each family), meiosis II separates identical sisters.</li>
<li><b>&ldquo;CIA&rdquo;</b>: <b>C</b>rossing over, <b>I</b>ndependent assortment, r<b>A</b>ndom fertilization.</li></ul>"""),
("Exam traps", """<ul><li>Cells after meiosis I are already <b>haploid</b>, even though each chromosome still has 2 chromatids.</li>
<li>Crossing over is <b>not</b> between sister chromatids, which are identical and would swap identical DNA.</li>
<li>DNA is replicated <b>once</b>, before meiosis I only.</li>
<li>Meiosis <b>shuffles</b> existing alleles; it does not create new alleles. Mutation does that.</li></ul>"""),
]

COMPARE = [
dict(title="Mitosis vs Meiosis", cols=["Mitosis", "Meiosis"], rows=[
 ("Function", "Growth, tissue repair, asexual reproduction", "Produces gametes (animals) or spores (plants and fungi) for sexual reproduction"),
 ("Number of divisions", "One", "Two (meiosis I and meiosis II)"),
 ("Daughter cells", "2", "4"),
 ("Ploidy of daughters", "Same as the parent (2n &rarr; 2n)", "Half of the parent (2n &rarr; n)"),
 ("Genetic makeup", "Identical to the parent and to each other", "Different from the parent and from each other"),
 ("Synapsis and crossing over", "Do not occur", "Occur in prophase I"),
 ("Metaphase alignment", "Individual chromosomes, single file", "MI: homologous <b>pairs</b>. MII: single file"),
 ("What separates in anaphase", "Sister chromatids", "AI: homologs. AII: sister chromatids"),
 ("Where (in animals)", "Somatic (body) cells", "Germ cells in the gonads (testes and ovaries)"),
], same=["Each is preceded by one round of DNA replication (S phase).", "Each uses a spindle, centrosomes (in animals) and kinetochores, with the same phase names (PMAT).",
         "Each ends with cytokinesis.", "Each is a conserved eukaryotic process, which is evidence of common ancestry."],
 note="&ldquo;Meiosis II is just like mitosis&rdquo; is only partly true. MII cells are haploid and, after crossing over, their sister chromatids are no longer identical."),
dict(title="Meiosis I vs Meiosis II", cols=["Meiosis I", "Meiosis II"], rows=[
 ("Nickname", "Reductional division", "Equational division"),
 ("Starting cell", "Diploid; replicated chromosomes", "Haploid; replicated chromosomes"),
 ("Prophase", "Synapsis, tetrads, crossing over", "No synapsis; chromosomes re-condense"),
 ("Metaphase plate", "Homologous pairs line up", "Individual chromosomes line up"),
 ("Anaphase", "Homologs separate; centromeres stay intact", "Centromeres split; sister chromatids separate"),
 ("Product", "2 haploid cells, chromosomes with 2 chromatids", "4 haploid cells, chromosomes with 1 chromatid"),
 ("Main source of variation", "Crossing over and independent assortment", "Separates sisters that crossing over made non-identical"),
], same=["Both have prophase, metaphase, anaphase and telophase, and use spindle fibres.", "Both end with cytokinesis.", "Neither is preceded by its own S phase; DNA was copied once, before meiosis I."]),
dict(title="Homologous Chromosomes vs Sister Chromatids", cols=["Homologous chromosomes", "Sister chromatids"], rows=[
 ("Origin", "One from the mother, one from the father", "Copies made by DNA replication in S phase"),
 ("Genetic content", "Same genes; alleles may differ", "Identical (until crossing over)"),
 ("Joined by", "Synapsis (prophase I only)", "Cohesins at the centromere"),
 ("Separate in", "Anaphase I", "Anaphase II (or mitotic anaphase)"),
 ("Count in a human G2 cell", "23 pairs", "46 pairs (92 chromatids)"),
], same=["Both carry the same genes at the same loci.", "Both are moved by kinetochore microtubules of the spindle."],
 note="In a diagram, a homologous pair is two differently coloured chromosomes. Sister chromatids are the two arms of one X-shaped chromosome."),
dict(title="The Three Sources of Genetic Variation", cols=["Crossing over", "Independent assortment", "Random fertilization"], rows=[
 ("When", "Prophase I", "Metaphase I", "Fertilization (after meiosis)"),
 ("What happens", "Non-sister chromatids exchange segments", "Each homologous pair orients randomly at the plate", "Any one sperm fuses with any one egg"),
 ("What it produces", "Recombinant chromosomes with new allele combinations", "2<sup>n</sup> possible gametes per individual", "(2<sup>n</sup>)<sup>2</sup> possible zygotes per couple"),
 ("Scale in humans", "1&ndash;3 crossovers per chromosome pair", "2<sup>23</sup> &asymp; 8.4 million", "&asymp; 70 trillion"),
], same=["All three reshuffle <b>existing</b> alleles; none creates new alleles.", "All three increase the genetic variation on which natural selection acts."]),
dict(title="Diploid (2n) vs Haploid (n) Cells", cols=["Diploid (2n)", "Haploid (n)"], rows=[
 ("Chromosome sets", "Two (one maternal, one paternal)", "One"),
 ("Homologous pairs present?", "Yes", "No; one of each type"),
 ("Human example", "Skin cell, zygote: 46", "Sperm, egg: 23"),
 ("Made by", "Mitosis of a 2n cell, or fertilization", "Meiosis (or mitosis of an n cell in plant gametophytes)"),
], same=["Both can contain replicated chromosomes (2 chromatids) after S phase.", "Both carry a complete set of genes: one copy of every gene in n, two copies in 2n."]),
]

VISUAL = [
dict(title="Name the stage", img="rv1_stages.svg", width="74%", lines=2,
 intro="The six cells below come from one organism with 2n = 4. Colour shows origin: pink = maternal, blue = paternal; long and short chromosome pairs. The cells are <b>not</b> in order.",
 qs=["Identify the stage shown in each of cells 1&ndash;6.", "Arrange the six cells in the order in which they occur.",
     "Identify the cell(s) that contain tetrads, and the cell that shows a chiasma.",
     "Explain how you told cell 4 apart from cell 1.", "Are the two cells in cell 5 haploid or diploid? Justify your answer."],
 ans=["1 = metaphase II; 2 = prophase I; 3 = anaphase II; 4 = metaphase I; 5 = telophase I and cytokinesis; 6 = anaphase I.",
      "2 &rarr; 4 &rarr; 6 &rarr; 5 &rarr; 1 &rarr; 3.",
      "Tetrads (synapsed homologous pairs, four chromatids) are in cells 2 and 4. The circled crossover point (chiasma) is in cell 2.",
      "In cell 4 the chromosomes line up as homologous <b>pairs</b> (one pink and one blue of each length, four chromatids per unit). In cell 1 single chromosomes line up in single file, and there is only one chromosome of each length (n = 2).",
      "Haploid. Each cell has one long and one short chromosome: one member of each homologous pair (n = 2). Each chromosome still has two sister chromatids, but ploidy depends on the number of chromosome <i>sets</i>, not on the number of chromatids."]),
dict(title="Read the DNA-content graph", img="rv1_dna.svg", width="88%", lines=2, newpage=True,
 intro="The graph shows the relative amount of DNA in one cell as it moves from interphase through meiosis. Points P&ndash;T mark five moments.",
 qs=["Describe the event taking place at point Q.", "Explain why the DNA content per cell halves between R and S.",
     "Explain why DNA content halves again between S and T, even though no DNA replication took place before it.",
     "A cell at P and a cell at S both contain 2 units of DNA. Describe one way their chromosomes differ.",
     "Predict how the graph would differ after point R if the cell divided by mitosis instead."],
 ans=["DNA replication (S phase). Each chromosome is copied to make two sister chromatids, so DNA doubles from 2 to 4 units.",
      "In anaphase I homologous chromosomes move to opposite poles, and cytokinesis then divides the DNA between two cells.",
      "In anaphase II sister chromatids separate, so each of the four cells gets half of the DNA of the cell it came from. No S phase comes between meiosis I and II.",
      "At P the cell is diploid (2n) and its chromosomes are unreplicated (one chromatid each). At S the cell is haploid (n) and each chromosome has two sister chromatids.",
      "DNA would drop once, from 4 to 2 units, and stay at 2. The daughter cells would be diploid, with the same DNA content as the cell at P."]),
]

LEVELS = [
("Foundation", "Recall and simple calculation", [
 dict(q="Define <i>homologous chromosomes</i>.", lines=1, sol="A pair of chromosomes, one inherited from each parent. They carry the same genes at the same loci and have the same size and centromere position, but they may carry different alleles."),
 dict(q="A species has 2n = 16. How many chromosomes are in each of its gametes?", lines=1, sol="n = 16 &divide; 2 = <b>8</b> chromosomes."),
 dict(q="In which phase of meiosis do synapsis and crossing over occur?", lines=1, sol="<b>Prophase I.</b>"),
 dict(q="How many chromatids does a human cell contain in G2?", lines=1, sol="There are 46 chromosomes, each with 2 sister chromatids: 46 &times; 2 = <b>92 chromatids</b>."),
 dict(q="State the number of cells produced by one round of meiosis, and their ploidy.", lines=1, sol="<b>Four haploid (n) cells</b>, genetically different from one another."),
 dict(q="Ignoring crossing over, how many genetically different gametes can an organism with 2n = 6 make?", lines=1, sol="n = 3, so 2<sup>3</sup> = <b>8</b> combinations."),
 dict(q="True or false? Correct it if false: &ldquo;Sister chromatids separate in anaphase I.&rdquo;", lines=1, sol="<b>False.</b> Homologous chromosomes separate in anaphase I. Sister chromatids separate in anaphase II."),
 dict(q="Name the three processes that generate genetic variation in sexually reproducing organisms.", lines=1, sol="Crossing over (prophase I), independent assortment (metaphase I) and random fertilization."),
]),
("Application", "Apply the rules to new situations", [
 dict(q="A cell from an animal with 2n = 8 contains 4 chromosomes, each made of two sister chromatids. Identify the stage(s) the cell could be in, and justify your answer.", lines=3,
  sol="The cell is haploid (4 = n) but its chromosomes are still replicated, so meiosis I is complete and meiosis II has not yet separated the sisters. It could be in <b>telophase I or cytokinesis (after division), prophase II or metaphase II</b>. It cannot be in G1, G2 or mitosis, because those cells would have 8 chromosomes."),
 dict(q="A cell in G1 contains 10 pg of DNA. Give the DNA content (a) in G2, (b) in each cell after telophase I, and (c) in each gamete.", lines=2,
  sol="(a) <b>20 pg</b>, because S phase doubles the DNA. (b) <b>10 pg</b>, because homologs are split between two cells. (c) <b>5 pg</b>, because sister chromatids are split between four cells."),
 dict(q="An organism has the genotype <i>AaBbCc</i>, with the three genes on different chromosomes. (a) How many types of gamete can it make? (b) What fraction of its gametes are <i>ABC</i>?", lines=2,
  sol="(a) Each heterozygous gene doubles the number of types: 2<sup>3</sup> = <b>8</b>. (b) &frac12; <i>A</i> &times; &frac12; <i>B</i> &times; &frac12; <i>C</i> = <b>1/8</b>, because the genes assort independently."),
 dict(q="Genes <i>A</i> and <i>B</i> lie close together on the same chromosome; one homolog carries <i>A B</i> and the other <i>a b</i>. Which gametes form if no crossing over occurs? Which extra gametes appear when crossing over occurs between the genes?", lines=3,
  sol="With no crossing over, only <b><i>AB</i> and <i>ab</i></b> (parental) gametes form, because the alleles travel together on one chromosome. A crossover between the loci in prophase I produces recombinant chromatids <b><i>Ab</i> and <i>aB</i></b>. These are usually less frequent, because a crossover between two close loci is uncommon."),
 dict(q="A horse (2n = 64) and a donkey (2n = 62) can produce a mule, which is almost always sterile. Use your understanding of meiosis to explain why.", lines=3,
  sol="The mule has 32 + 31 = <b>63 chromosomes</b>, and its horse and donkey chromosomes are not fully homologous. In prophase I, chromosomes cannot all pair (synapse) with a homolog, and one has no partner at all. Homologs therefore do not separate evenly in anaphase I, and the gametes get unbalanced chromosome sets that cannot produce a viable embryo."),
 dict(q="Two parents of a species with 2n = 8 mate. Ignoring crossing over, how many chromosome combinations are possible in their offspring? Show your work.", lines=2,
  sol="Each parent makes 2<sup>4</sup> = 16 kinds of gamete. Random fertilization gives 16 &times; 16 = <b>256</b> possible zygote combinations."),
]),
("AP Exam Level", "Data analysis, experimental design and justification: free-response style", [
 dict(q="""Synapsis depends on a protein scaffold, the <b>synaptonemal complex (SC)</b>. Researchers compared wild-type yeast with a mutant that cannot build the SC. Each strain underwent meiosis, and the spores (haploid products) were tested.
<table class="t data" style="margin:.06in auto"><thead><tr><th>Strain</th><th>Crossovers per meiosis</th><th>Viable spores (%)</th><th>Aneuploid spores (%)</th></tr></thead>
<tbody><tr><td>Wild type</td><td>90</td><td>96</td><td>1</td></tr><tr><td>SC mutant</td><td>12</td><td>31</td><td>44</td></tr></tbody></table>
<ol type="a" class="sub"><li><b>Identify</b> the independent variable and one dependent variable.</li><li><b>Describe</b> the role of synapsis in prophase I.</li>
<li><b>Explain</b> why loss of the SC increases the percentage of aneuploid spores.</li><li><b>Predict</b> how genetic variation among viable spores of the mutant would compare with wild type. <b>Justify</b> your prediction.</li></ol>""", lines=6,
  sol="""(a) Independent variable: strain (whether the SC is present). Dependent variable: crossovers per meiosis, spore viability, or % aneuploid spores.<br>
(b) Synapsis holds homologous chromosomes tightly together along their length as a tetrad. This lets non-sister chromatids cross over, and the resulting chiasmata keep the homologs paired until anaphase I.<br>
(c) Without the SC, few crossovers or chiasmata form, so homologs are not held together and do not orient correctly toward opposite poles. In anaphase I they segregate randomly and often move to the same pole (nondisjunction), giving spores with extra or missing chromosomes (aneuploid). Many of these are not viable.<br>
(d) Variation would be <b>lower</b>. Crossovers dropped from 90 to 12, so far fewer recombinant chromosomes form. Independent assortment still produces some variation."""),
 dict(q="""A plant species has a haploid number of n = 12.
<ol type="a" class="sub"><li><b>Calculate</b> the number of chromosome combinations possible in its gametes from independent assortment alone.</li>
<li><b>Calculate</b> the number of possible zygote combinations when two plants are crossed.</li>
<li><b>Explain</b> why the true number of genetically different gametes is far larger than your answer to (a).</li>
<li>A fungal pathogen spreads through the region. <b>Explain</b> how the variation produced by meiosis could increase the likelihood that the population survives.</li></ol>""", lines=5,
  sol="""(a) 2<sup>12</sup> = <b>4,096</b>.<br>(b) 4,096 &times; 4,096 = <b>16,777,216</b> (&asymp; 1.7 &times; 10<sup>7</sup>).<br>
(c) Crossing over in prophase I creates recombinant chromatids. Each chromosome can then carry new combinations of maternal and paternal alleles, which multiplies the possibilities far beyond whole-chromosome assortment.<br>
(d) The offspring vary genetically, so some are more likely to carry allele combinations that give resistance to the pathogen. Those individuals survive and reproduce more, passing on the resistance alleles (natural selection), so the population can persist and adapt."""),
 dict(q="""<i>Daphnia</i> (water fleas) reproduce asexually by mitosis when conditions are favourable. When ponds start to dry or crowd, they switch to sexual reproduction by meiosis and fertilization.
<ol type="a" class="sub"><li><b>Describe</b> how the offspring of the two modes differ genetically.</li>
<li><b>Make a claim</b> about why switching to sexual reproduction under stress is advantageous.</li>
<li><b>Support</b> your claim by naming two specific events in meiosis and explaining how each contributes.</li></ol>""", lines=5,
  sol="""(a) Asexual (mitotic) offspring are genetically identical to the mother and to each other (clones). Sexual offspring are genetically different from each parent and from each other.<br>
(b) When the environment changes in ways that are hard to predict, genetically varied offspring improve the chance that at least some carry combinations suited to the new conditions, which increases the population's survival.<br>
(c) <b>Crossing over</b> in prophase I exchanges segments between non-sister chromatids and makes recombinant chromosomes. <b>Independent assortment</b> in metaphase I distributes maternal and paternal homologs randomly, giving 2<sup>n</sup> combinations. (Random fertilization of these varied gametes adds further variety.)"""),
]),
]

CARDS = [
("Homologous chromosomes", "A pair of chromosomes, one from each parent, with the same genes in the same order. Alleles may differ."),
("Sister chromatids", "Two identical copies of one chromosome made in S phase, joined at the centromere."),
("Diploid vs haploid", "Diploid (2n): two sets of chromosomes. Haploid (n): one set. Humans: 46 vs 23."),
("What does meiosis produce?", "Four genetically different haploid cells (gametes in animals) from one diploid cell."),
("Synapsis", "Pairing of homologous chromosomes along their length in prophase I, forming a tetrad."),
("Crossing over", "Exchange of segments between non-sister chromatids of homologs in prophase I. It produces recombinant chromosomes."),
("Chiasma", "The visible X-shaped site where crossing over occurred between non-sister chromatids."),
("Independent assortment", "In metaphase I each homologous pair orients randomly, giving 2<sup>n</sup> gamete combinations."),
("Random fertilization", "Any sperm can fuse with any egg. Humans: about 70 trillion possible zygotes."),
("What separates in anaphase I?", "Homologous chromosomes (sister chromatids stay joined)."),
("What separates in anaphase II?", "Sister chromatids."),
("When does the cell become haploid?", "At the end of meiosis I (telophase I and cytokinesis)."),
("DNA replication in meiosis", "Once only, in S phase before meiosis I. There is no S phase before meiosis II."),
("Chromatids in a human G2 cell", "92 (46 chromosomes &times; 2)."),
("Formula: gamete combinations", "2<sup>n</sup>, where n is the haploid number."),
("Formula: zygote combinations", "2<sup>n</sup> &times; 2<sup>n</sup> = (2<sup>n</sup>)<sup>2</sup>."),
("Metaphase I vs metaphase II", "MI: homologous pairs line up. MII: individual chromosomes line up in single file."),
("Mitosis vs meiosis: products", "Mitosis: 2 identical diploid cells. Meiosis: 4 different haploid cells."),
("Similarity: mitosis and meiosis", "Both are preceded by one S phase, use a spindle, have PMAT phases and end in cytokinesis."),
("Does meiosis create new alleles?", "No. It reshuffles existing alleles. New alleles come from mutation."),
("Why is meiosis evidence of common ancestry?", "The same meiotic machinery is conserved across eukaryotes."),
("Tetrad", "A synapsed homologous pair: 2 chromosomes = 4 chromatids."),
("Why does fertilization need meiosis?", "Meiosis halves the chromosome number, so n + n restores 2n and the number stays constant each generation."),
("Mnemonic: sources of variation", "CIA: Crossing over, Independent assortment, rAndom fertilization."),
]
