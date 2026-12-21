LESSON = 5
TOPICS = "5.6"
TITLE = "Chromosomal Inheritance"

CAN = [
    "Explain how the behaviour of chromosomes in meiosis accounts for Mendel's laws (the chromosomal theory of inheritance).",
    "Describe how nondisjunction in meiosis I or meiosis II produces aneuploid gametes, and predict their chromosome numbers.",
    "Read a karyotype: count the chromosomes, identify the sex chromosomes and name the condition.",
    "Distinguish aneuploidy from polyploidy, and trisomy from monosomy, with examples.",
    "Explain how single-gene mutations (sickle-cell disease, Tay-Sachs, Huntington's) and chromosomal changes cause human disorders.",
    "Discuss ethical, social and medical issues raised by human genetic testing.",
]

CHEAT = [
("Chromosomal theory of inheritance", """<p>Genes are on chromosomes, and chromosome behaviour in meiosis explains Mendel's laws:</p>
<ul><li>Homologs separate in anaphase I &rarr; <b>segregation</b>.</li><li>Pairs orient randomly in metaphase I &rarr; <b>independent assortment</b>.</li></ul>"""),
("Nondisjunction", """<ul><li>Homologs (in <b>meiosis I</b>) or sister chromatids (in <b>meiosis II</b>) fail to separate.</li>
<li><b>MI error</b>: all 4 gametes abnormal (2 &times; n + 1, 2 &times; n &minus; 1).</li>
<li><b>MII error</b>: 2 abnormal (n + 1, n &minus; 1) and 2 normal (n).</li>
<li>n + 1 gamete &times; normal gamete &rarr; <b>trisomy</b> (2n + 1). n &minus; 1 gamete &times; normal gamete &rarr; <b>monosomy</b> (2n &minus; 1).</li></ul>"""),
("Human chromosomal conditions", """<table class="cs-t"><tr><th>Condition</th><th>Karyotype</th><th>Notes</th></tr>
<tr><td>Down syndrome</td><td>47, +21</td><td>Risk rises with maternal age</td></tr>
<tr><td>Klinefelter syndrome</td><td>47, XXY</td><td>Male; usually infertile</td></tr>
<tr><td>Turner syndrome</td><td>45, X</td><td>Female; the only viable human monosomy</td></tr>
<tr><td>Trisomy X</td><td>47, XXX</td><td>Female; often mild</td></tr></table>"""),
("Aneuploidy vs polyploidy", """<ul><li><b>Aneuploidy</b>: one or a few chromosomes extra or missing (2n &plusmn; 1). It is usually harmful in animals.</li>
<li><b>Polyploidy</b>: whole extra <b>sets</b> (3n, 4n). It is common and often beneficial in plants (wheat 6n, strawberry 8n, seedless banana 3n).</li></ul>"""),
("Single-gene disorders (CED examples)", """<ul><li><b>Sickle-cell disease</b> (autosomal recessive): a point mutation (A&rarr;T) changes glutamic acid to valine in &beta;-globin. Haemoglobin polymerizes, cells sickle and block capillaries.</li>
<li><b>Tay-Sachs</b> (autosomal recessive): lack of a lysosomal enzyme, so lipids build up in brain cells.</li>
<li><b>Huntington's disease</b> (autosomal dominant): late onset, nerve degeneration.</li>
<li><b>Colour blindness</b> (X-linked recessive).</li></ul>"""),
("Reading a karyotype", """<ol><li>Count all chromosomes (normal: 46).</li><li>Check the sex chromosomes (XX female, XY male).</li>
<li>Look for an extra or missing chromosome (+21, XXY, X).</li><li>Write it as number, sex chromosomes, change: <b>47, XY, +21</b>.</li></ol>"""),
("Ethical, social, medical issues", """<ul><li><b>Genetic testing</b> (carrier, prenatal, presymptomatic) gives information for medical and reproductive choices.</li>
<li>Concerns: <b>privacy</b> and ownership of genetic data, <b>discrimination</b> (insurance, employment), consent, unequal <b>access</b> to tests and treatment, and the psychological impact of testing for untreatable diseases (Huntington's).</li></ul>"""),
("Mnemonics", """<ul><li><b>&ldquo;MI messes up all four; MII messes up only two.&rdquo;</b></li>
<li><b>&ldquo;An-euploidy = Any one chromosome; Poly-ploidy = Plenty of sets.&rdquo;</b></li></ul>"""),
("Exam traps", """<ul><li>A trisomy is <b>not</b> polyploidy: only one chromosome is extra.</li><li>Down syndrome is usually <b>not</b> inherited from an affected parent; it comes from a new nondisjunction event.</li>
<li>A mutation in a body cell is not passed to offspring; only germ-line mutations are.</li></ul>"""),
]

COMPARE = [
dict(title="Aneuploidy vs Polyploidy", cols=["Aneuploidy", "Polyploidy"], rows=[
 ("Definition", "An abnormal number of one or a few chromosomes", "One or more complete extra sets of chromosomes"),
 ("Notation", "2n + 1 (trisomy), 2n &minus; 1 (monosomy)", "3n (triploid), 4n (tetraploid)"),
 ("Usual cause", "Nondisjunction of one pair in meiosis", "Nondisjunction of all chromosomes, or failure of cytokinesis"),
 ("Effect in animals", "Usually harmful (gene dosage imbalance)", "Usually lethal"),
 ("Effect in plants", "Often harmful", "Common; often larger, vigorous plants and a route to new species"),
 ("Example", "Down syndrome (47, +21)", "Bread wheat (6n), seedless banana (3n)"),
], same=["Both are changes in chromosome number, not in DNA sequence.", "Both can come from errors in meiosis.", "Both can be seen in a karyotype."]),
dict(title="Trisomy vs Monosomy", cols=["Trisomy (2n + 1)", "Monosomy (2n &minus; 1)"], rows=[
 ("Chromosome count (human)", "47", "45"),
 ("Gamete involved", "n + 1 gamete fertilized by a normal gamete", "n &minus; 1 gamete fertilized by a normal gamete"),
 ("Human examples", "Down (+21), Klinefelter (XXY), Patau (+13), Edwards (+18)", "Turner (45, X)"),
 ("Viability", "Some survive (small autosomes, sex chromosomes)", "Autosomal monosomy is lethal; only 45, X can survive"),
], same=["Both are forms of aneuploidy.", "Both usually arise from nondisjunction in a parent's meiosis.", "Both upset the dosage (number of copies) of many genes at once."]),
dict(title="Nondisjunction in Meiosis I vs Meiosis II", cols=["Meiosis I", "Meiosis II"], rows=[
 ("What fails to separate", "Homologous chromosomes", "Sister chromatids"),
 ("Abnormal gametes", "All 4 (2 &times; n + 1, 2 &times; n &minus; 1)", "2 of 4 (1 &times; n + 1, 1 &times; n &minus; 1); 2 normal"),
 ("Extra copies in an n + 1 gamete", "One maternal-origin and one paternal-origin homolog (different)", "Two copies of the same homolog (identical, except for crossover regions)"),
 ("Most common origin of trisomy 21", "Maternal meiosis I (about 3/4 of cases)", "Less common"),
], same=["Both produce aneuploid gametes.", "Both become more likely with maternal age in humans.", "Both make trisomic or monosomic zygotes when the abnormal gamete is fertilized."]),
dict(title="Single-Gene Disorders vs Chromosomal Disorders", cols=["Single-gene disorders", "Chromosomal disorders"], rows=[
 ("Cause", "A mutation in one gene (base change, insertion, deletion)", "Abnormal chromosome number or structure"),
 ("Scale", "One gene product", "Many genes at once"),
 ("Inheritance", "Mendelian: autosomal dominant or recessive, or X-linked", "Usually a new nondisjunction event, not inherited"),
 ("Detection", "DNA test, protein or enzyme assay", "Karyotype"),
 ("Examples", "Sickle-cell disease, Tay-Sachs, Huntington's, cystic fibrosis", "Down, Turner, Klinefelter syndromes"),
], same=["Both can be detected by prenatal or carrier testing.", "Both alter the amount or structure of proteins and so the phenotype.", "Both raise ethical questions about testing and reproductive choices."]),
dict(title="Genetic Testing: Benefits vs Concerns", cols=["Benefits", "Concerns"], rows=[
 ("Medical", "Early diagnosis and treatment (e.g. newborn PKU screening and diet)", "Results may be uncertain; some diseases have no treatment"),
 ("Reproductive", "Carrier testing lets couples make informed choices", "Prenatal decisions raise moral and religious questions"),
 ("Personal", "Knowledge, planning, peace of mind", "Anxiety (e.g. presymptomatic Huntington's test); unexpected family information"),
 ("Social", "Research advances; targeted therapies", "Privacy, ownership of data, discrimination, unequal access to testing and treatment"),
], same=["Both sides concern how genetic information is used.", "Both involve informed consent and genetic counselling.", "Both are among the ethical, social and medical issues the CED asks you to discuss."]),
]

VISUAL = [
dict(title="Follow the nondisjunction", img="rv5_nondisj.svg", width="84%", lines=2,
 intro="One homologous pair (pink = maternal, blue = paternal) is followed through meiosis. In each panel one division fails to separate the chromosomes correctly.",
 qs=["Label each gamete 1&ndash;8 as n + 1, n &minus; 1 or n.", "Explain why nondisjunction in meiosis I makes more abnormal gametes than nondisjunction in meiosis II.",
     "If this pair is human chromosome 21, give the chromosome number of the zygote when gamete 1 and when gamete 3 is fertilized by a normal sperm.",
     "Compare the two extra chromosomes in gamete 1 with those in gamete 5.",
     "Identify the condition caused by fertilizing gamete 1 or gamete 5 with a normal gamete."],
 ans=["Gametes 1, 2 and 5: <b>n + 1</b>. Gametes 3, 4 and 6: <b>n &minus; 1</b>. Gametes 7 and 8: <b>n</b>.",
      "In meiosis I both homologs go to one cell, so <i>both</i> products of meiosis I are abnormal and all four gametes inherit the error. In meiosis II only one cell's sister chromatids fail to separate; the other cell divides normally, giving 2 normal gametes.",
      "Gamete 1 + normal sperm: 24 + 23 = <b>47</b> (trisomy 21). Gamete 3 + normal sperm: 22 + 23 = <b>45</b> (monosomy 21, not viable).",
      "Gamete 1 has one maternal and one paternal homolog (<b>different</b> homologs, an MI error). Gamete 5 has two copies of the same (maternal) chromosome, the former <b>sister chromatids</b> (an MII error).",
      "<b>Trisomy</b> (for chromosome 21, Down syndrome)."]),
dict(title="Read the karyotype", img="rv5_karyo.svg", width="90%", lines=2, newpage=True,
 intro="The karyotype was prepared from a patient's white blood cells. Chromosomes are arranged in pairs by size and centromere position.",
 qs=["Count the total number of chromosomes and identify the sex chromosomes.", "Write the karyotype in standard notation and name the condition.",
     "Is the condition an example of aneuploidy or polyploidy? Justify your answer.",
     "Describe one way nondisjunction in the <b>father</b> could produce this karyotype.", "Describe one way nondisjunction in the <b>mother</b> could produce this karyotype."],
 ans=["<b>47</b> chromosomes; sex chromosomes <b>X, X and Y</b> (two large X, one small Y).", "<b>47, XXY</b>: Klinefelter syndrome (male).",
      "<b>Aneuploidy</b>: only one chromosome is extra; the rest are normal pairs. Polyploidy would mean a whole extra set (69 chromosomes).",
      "X and Y fail to separate in the father's <b>meiosis I</b>, giving an XY sperm, which fertilizes a normal X egg.",
      "The two X homologs (meiosis I) or X sister chromatids (meiosis II) fail to separate, giving an XX egg, which is fertilized by a Y sperm."]),
]

LEVELS = [
("Foundation", "Recall and simple calculation", [
 dict(q="Define <i>nondisjunction</i>.", lines=1, sol="Failure of homologous chromosomes (meiosis I) or sister chromatids (meiosis II, or mitosis) to separate in anaphase."),
 dict(q="How many chromosomes are in the body cells of a person with Down syndrome? With Turner syndrome?", lines=1, sol="Down syndrome: <b>47</b> (three copies of 21). Turner syndrome: <b>45</b> (one X)."),
 dict(q="What is a karyotype, and what can it detect?", lines=1, sol="An ordered display of an individual's chromosomes in pairs by size, banding and centromere position. It detects abnormal chromosome number and large structural changes (not single-base mutations)."),
 dict(q="State the chromosomal theory of inheritance.", lines=1, sol="Mendelian genes are located on chromosomes, and the behaviour of chromosomes during meiosis and fertilization accounts for patterns of inheritance."),
 dict(q="Define <i>polyploidy</i> and give one example.", lines=1, sol="Having more than two complete sets of chromosomes, e.g. bread wheat (6n) or seedless bananas (3n)."),
 dict(q="Name the factor most strongly linked to an increased risk of trisomy 21.", lines=1, sol="<b>Maternal age</b> (advanced age of the mother)."),
 dict(q="Sickle-cell disease and Huntington's disease: give the inheritance pattern of each.", lines=1, sol="Sickle-cell: <b>autosomal recessive</b>. Huntington's: <b>autosomal dominant</b>."),
 dict(q="Give one ethical concern raised by genetic testing.", lines=1, sol="Any one of: privacy of genetic information; discrimination by insurers or employers; psychological harm from results for untreatable diseases; unequal access; consent (especially for tests on children)."),
]),
("Application", "Multi-step problems", [
 dict(q="A cell with 2n = 8 undergoes meiosis, and one homologous pair fails to separate in meiosis I. Give the number of chromosomes in each of the four gametes.", lines=2,
  sol="The meiosis I products have 5 and 3 chromosomes. Meiosis II is normal, so the gametes have <b>5, 5, 3 and 3</b>."),
 dict(q="Repeat the previous problem for nondisjunction of one chromosome's sister chromatids in meiosis II (in one of the two cells).", lines=2,
  sol="Meiosis I is normal (4 + 4). In one cell the sisters do not separate, giving 5 and 3; the other cell gives 4 and 4. Gametes: <b>5, 3, 4, 4</b>."),
 dict(q="A tetraploid plant (4n = 28) is crossed with a diploid plant (2n = 14) of the same species. Give the chromosome number of the offspring and explain why it is usually sterile.", lines=3,
  sol="Gametes: 14 (from 4n) + 7 (from 2n) = <b>21 (3n, triploid)</b>. In meiosis, three copies of each chromosome cannot pair and separate evenly, so the gametes get unbalanced chromosome numbers and are not viable."),
 dict(q="Describe how a single base change in the &beta;-globin gene leads to the symptoms of sickle-cell disease.", lines=4,
  sol="A substitution (A&rarr;T) changes one codon, so <b>valine replaces glutamic acid</b> in &beta;-globin. The hydrophobic valine causes deoxygenated haemoglobin to polymerize into fibres, which distort red blood cells into a sickle shape. Sickled cells block small blood vessels (pain, organ damage) and are destroyed early (anaemia). One mutation therefore affects many traits."),
 dict(q="A woman whose father had Huntington's disease is 25 and has no symptoms. What is the probability she carries the allele? Give one argument for and one against her being tested.", lines=3,
  sol="Her father was <i>Hh</i> (most likely), so P = <b>&frac12;</b>. For: knowledge helps with life and reproductive planning and with joining clinical trials. Against: no cure exists, so a positive result can cause great distress; there is a risk of discrimination; results also reveal information about relatives."),
 dict(q="A couple has a child with Turner syndrome (45, X). The child's X carries the father's colour-blindness allele. In which parent did nondisjunction occur? Explain.", lines=3,
  sol="In the <b>mother</b>. The child's only X came from the father, so the egg must have had no sex chromosome (n &minus; 1), caused by nondisjunction of the X chromosomes in her meiosis."),
]),
("AP Exam Level", "Data analysis, experimental design and justification: free-response style", [
 dict(q="""The incidence of trisomy 21 at birth was recorded for mothers of different ages:
<table class="t data" style="margin:.06in auto"><thead><tr><th>Maternal age (years)</th><th>20</th><th>25</th><th>30</th><th>35</th><th>40</th><th>45</th></tr></thead>
<tbody><tr><td>Trisomy 21 per 1,000 births</td><td>0.7</td><td>0.8</td><td>1.1</td><td>2.9</td><td>10.0</td><td>33.0</td></tr></tbody></table>
<ol type="a" class="sub"><li><b>Describe</b> the relationship between maternal age and incidence.</li><li><b>Calculate</b> how many times more likely trisomy 21 is at a maternal age of 40 than at 25.</li>
<li>Human oocytes begin meiosis I before birth and stay arrested in prophase I until ovulation. <b>Propose</b> an explanation for the data.</li>
<li>Sperm are produced continuously from puberty. <b>Explain</b> why paternal age has a much smaller effect.</li></ol>""", lines=6,
  sol="""(a) Incidence rises slowly up to about age 30 and then increases <b>exponentially</b> after 35.<br>
(b) 10.0 &divide; 0.8 = <b>12.5 times</b>.<br>
(c) Oocytes of a 40-year-old have been held in prophase I for about 40 years. Over time the cohesion proteins that hold homologs or chiasmata together weaken, so homologs are more likely to separate incorrectly in anaphase I (nondisjunction). The result is n + 1 eggs that form trisomic zygotes.<br>
(d) Sperm are made continuously from fresh cells that complete meiosis within weeks, so their chromosomes are not held in arrest for decades and are less exposed to age-related breakdown of cohesion."""),
 dict(q="""A child has Down syndrome. DNA markers on chromosome 21 show that the child carries three copies: one paternal marker (P1) and two maternal markers. The mother's two chromosome-21 homologs carry markers M1 and M2.
<ol type="a" class="sub"><li>The child's maternal markers are M1 and M2. <b>Identify</b> the meiotic division in which nondisjunction occurred, and <b>justify</b> your answer.</li>
<li><b>Predict</b> the child's maternal markers if nondisjunction had happened in meiosis II.</li>
<li><b>Explain</b> why a karyotype could diagnose the trisomy but could not show which division failed.</li>
<li>The parents ask about the risk for a future child. <b>Identify</b> one piece of information a genetic counsellor would use, and one ethical issue to discuss.</li></ol>""", lines=6,
  sol="""(a) <b>Meiosis I.</b> M1 and M2 are on different homologs. Both reaching the egg means the homologs did not separate in anaphase I.<br>
(b) Two copies of the <b>same</b> marker (M1 M1 or M2 M2), because sister chromatids carry identical markers (ignoring crossing over near the marker).<br>
(c) A karyotype shows the <b>number</b> and structure of chromosomes (three 21s), but homologous chromosomes look the same under the microscope. DNA markers are needed to tell maternal and paternal copies apart.<br>
(d) Information: maternal age; whether the cause is free trisomy (a new event, low recurrence) or an inherited translocation (higher recurrence, found by parental karyotypes). Ethical issue: the use of prenatal testing and decisions about the pregnancy, the privacy of the results, or access to testing and support services."""),
 dict(q="""Sickle-cell disease is autosomal recessive (<i>Hb</i><sup>S</sup>). Two parents are both <i>Hb</i><sup>A</sup><i>Hb</i><sup>S</sup> carriers.
<ol type="a" class="sub"><li><b>Calculate</b> the probability that their first child has sickle-cell disease and the probability that an unaffected child is a carrier.</li>
<li><b>Explain</b> how a single nucleotide change can affect many different organ systems (pleiotropy).</li>
<li>In regions with malaria, carriers survive malaria better than either homozygote. <b>Predict</b> the effect on the frequency of the <i>Hb</i><sup>S</sup> allele there, and <b>justify</b> it.</li>
<li>A national programme proposes screening all newborns for sickle-cell disease. <b>Describe</b> one benefit and one concern.</li></ol>""", lines=6,
  sol="""(a) P(<i>Hb</i><sup>S</sup><i>Hb</i><sup>S</sup>) = <b>&frac14;</b>. Unaffected children are AA : AS = 1 : 2, so P(carrier) = <b>2/3</b>.<br>
(b) The change alters one amino acid in haemoglobin, a protein that every red blood cell needs. Sickled cells block vessels in many organs (spleen, kidneys, lungs, brain, joints) and break down early (anaemia, fatigue). One altered protein therefore produces many phenotypic effects.<br>
(c) The allele stays at a <b>relatively high frequency</b>. Heterozygotes survive and reproduce more than <i>AA</i> individuals, who are more likely to die of malaria, and <i>SS</i> individuals, who suffer sickle-cell disease. Selection therefore keeps both alleles in the population (heterozygote advantage).<br>
(d) Benefit: early diagnosis allows preventive treatment (antibiotics, vaccinations, monitoring) that reduces childhood deaths. Concern: privacy and storage of the genetic data; identifying carriers may reveal family information; stigma or discrimination; follow-up care must be available and affordable."""),
]),
]

CARDS = [
("Chromosomal theory of inheritance", "Genes are on chromosomes; chromosome behaviour in meiosis explains Mendel's laws."),
("Nondisjunction", "Failure of homologs (MI) or sister chromatids (MII) to separate."),
("MI nondisjunction: abnormal gametes", "All 4 (two n + 1, two n &minus; 1)."),
("MII nondisjunction: abnormal gametes", "2 of 4 (one n + 1, one n &minus; 1); 2 normal."),
("Aneuploidy", "Abnormal number of one or a few chromosomes (2n + 1, 2n &minus; 1)."),
("Polyploidy", "Extra complete sets of chromosomes (3n, 4n); common in plants."),
("Trisomy", "Three copies of one chromosome (2n + 1)."),
("Monosomy", "One copy of one chromosome (2n &minus; 1)."),
("Down syndrome", "Trisomy 21 (47, +21); risk rises with maternal age."),
("Klinefelter syndrome", "47, XXY male."),
("Turner syndrome", "45, X female; the only viable human monosomy."),
("Karyotype", "An ordered picture of chromosome pairs; detects number and large structural changes."),
("Why does maternal age matter?", "Oocytes are arrested in prophase I for decades; cohesion weakens, so nondisjunction becomes more likely."),
("Sickle-cell mutation", "A to T substitution: glutamic acid &rarr; valine in &beta;-globin. Autosomal recessive."),
("Tay-Sachs disease", "Autosomal recessive; missing lysosomal enzyme, so lipids build up in brain cells."),
("Huntington's disease", "Autosomal dominant; late-onset nerve degeneration."),
("Pleiotropy", "One gene affects many traits (e.g. sickle-cell)."),
("Triploid organisms are usually sterile because&hellip;", "Three homologs cannot pair and separate evenly in meiosis."),
("Is Down syndrome usually inherited?", "No. It usually comes from a new nondisjunction event in a parent's meiosis."),
("Gamete n + 1 &times; normal gamete", "Trisomic zygote (2n + 1)."),
("Gamete n &minus; 1 &times; normal gamete", "Monosomic zygote (2n &minus; 1)."),
("Ethical issues of genetic testing", "Privacy, discrimination, consent, access, the psychological impact of results."),
("Benefit of newborn screening", "Early treatment (e.g. a PKU diet, care for sickle-cell disease) prevents harm."),
("Polyploid crop examples", "Bread wheat (6n), strawberry (8n), seedless banana (3n)."),
]
