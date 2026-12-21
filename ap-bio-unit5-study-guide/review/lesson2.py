LESSON = 2
TOPICS = "5.3"
TITLE = "Mendelian Genetics"

def _al(s):
    return "".join(f"<i>{c}</i>" for c in s)
def _pun():
    g = ["AB", "Ab", "aB", "ab"]
    blank = {("Ab", "aB"): 1, ("ab", "Ab"): 2, ("aB", "aB"): 3, ("ab", "ab"): 4}
    def geno(x, y):
        return "".join(sorted([x[0], y[0]], key=lambda c: (c.islower(),))) + "".join(sorted([x[1], y[1]], key=lambda c: (c.islower(),)))
    rows = ["<tr><th class='corner'></th>" + "".join(f"<th class='mg'>{_al(t)}</th>" for t in g) + "</tr>"]
    for l in g:
        cells = []
        for t in g:
            k = blank.get((l, t))
            if k:
                cells.append(f"<td style='background:#fff5e1'><span style='display:inline-flex;width:17pt;height:17pt;border-radius:50%;background:#e08a00;color:#fff;font:900 9.5pt Inter;align-items:center;justify-content:center'>{k}</span></td>")
            else:
                cells.append(f"<td>{_al(geno(t, l))}</td>")
        rows.append(f"<tr><th class='pg'>{_al(l)}</th>" + "".join(cells) + "</tr>")
    return "<table class='pun big' style='margin:.04in auto'>" + "".join(rows) + "</table><div class='pun-cap'>Cross: <i>AaBb</i> &times; <i>AaBb</i> (genes on different chromosomes)</div>"

CAN = [
    "Use correct vocabulary: gene, allele, genotype, phenotype, homozygous, heterozygous, dominant, recessive.",
    "State Mendel's laws of segregation and independent assortment and link each to a stage of meiosis.",
    "Set up and solve monohybrid, dihybrid and test crosses, giving both genotypic and phenotypic ratios.",
    "Apply the product rule (&ldquo;and&rdquo;) and the sum rule (&ldquo;or&rdquo;) to genetics problems.",
    "Use the branch (fork) method to solve crosses involving three or more genes without a giant Punnett square.",
    "Read a pedigree and decide whether a trait is autosomal dominant or autosomal recessive, with evidence.",
    "Perform a chi-square test and decide whether to reject the null hypothesis.",
    "Explain how shared DNA, a shared genetic code and conserved processes support common ancestry.",
]

CHEAT = [
("Vocabulary", """<ul><li><b>Genotype</b>: allele combination (<i>Aa</i>). <b>Phenotype</b>: observable trait (purple flowers).</li>
<li><b>Homozygous</b>: two identical alleles (<i>AA</i>, <i>aa</i>). <b>Heterozygous</b>: two different alleles (<i>Aa</i>).</li>
<li><b>Dominant</b> allele: shows in the heterozygote. <b>Recessive</b>: shows only when homozygous.</li>
<li><b>True-breeding</b>: homozygous, so it gives the same phenotype every generation.</li>
<li><b>P, F<sub>1</sub>, F<sub>2</sub></b>: parental, first and second filial generations.</li></ul>"""),
("Mendel's two laws", """<ol><li><b>Segregation</b>: the two alleles of a gene separate, so each gamete gets one. Basis: homologs separate in <b>anaphase I</b>.</li>
<li><b>Independent assortment</b>: alleles of genes on <b>different</b> chromosomes sort independently. Basis: random orientation of pairs in <b>metaphase I</b>.</li></ol>
<p class="cs-n">Each offspring gets one allele of every gene from each parent.</p>"""),
("Ratios to know cold", """<table class="cs-t"><tr><th>Cross</th><th>Genotypes</th><th>Phenotypes</th></tr>
<tr><td><i>Aa</i> &times; <i>Aa</i></td><td>1 : 2 : 1</td><td>3 : 1</td></tr>
<tr><td><i>Aa</i> &times; <i>aa</i> (test cross)</td><td>1 : 1</td><td>1 : 1</td></tr>
<tr><td><i>AA</i> &times; <i>aa</i></td><td>all <i>Aa</i></td><td>all dominant</td></tr>
<tr><td><i>AaBb</i> &times; <i>AaBb</i></td><td>9 classes</td><td>9 : 3 : 3 : 1</td></tr>
<tr><td><i>AaBb</i> &times; <i>aabb</i></td><td>1:1:1:1</td><td>1 : 1 : 1 : 1</td></tr></table>"""),
("Probability rules", """<ul><li><b>Product rule</b> (&ldquo;and&rdquo;, independent events): multiply. P(<i>aa</i> and <i>bb</i>) = &frac14; &times; &frac14; = 1/16.</li>
<li><b>Sum rule</b> (&ldquo;or&rdquo;, mutually exclusive outcomes): add. P(heterozygote from <i>Aa</i> &times; <i>Aa</i>) = P(<i>A</i> egg, <i>a</i> sperm) + P(<i>a</i> egg, <i>A</i> sperm) = &frac14; + &frac14; = &frac12;.</li>
<li>Each child is an <b>independent</b> event: past children do not change the odds.</li>
<li><b>Fork method</b>: split a multi-gene cross into one-gene crosses, then multiply. <i>AaBbCc</i> &times; <i>AaBbCc</i> &rarr; P(<i>aabbcc</i>) = (&frac14;)<sup>3</sup> = 1/64.</li></ul>"""),
("Solving any cross: 5 steps", """<ol><li>Assign symbols and write the parental genotypes.</li><li>List each parent's gametes (one allele per gene).</li>
<li>Build a Punnett square or use the fork method.</li><li>Count the genotypes, then translate them into phenotypes.</li><li>Report the ratio or probability, simplified.</li></ol>"""),
("Pedigree rules", """<ul><li>Two <b>unaffected</b> parents have an affected child &rarr; <b>recessive</b>.</li>
<li>Two <b>affected</b> parents have an unaffected child &rarr; <b>dominant</b>.</li>
<li>Recessive traits often <b>skip generations</b>; dominant traits appear in every generation.</li>
<li>Autosomal traits affect males and females about equally.</li></ul>"""),
("Chi-square (&chi;<sup>2</sup>) test", """<p>&chi;<sup>2</sup> = &Sigma; (o &minus; e)<sup>2</sup> / e. &nbsp; df = number of classes &minus; 1. Use p = 0.05.</p>
<table class="cs-t"><tr><th>df</th><td>1</td><td>2</td><td>3</td><td>4</td></tr><tr><th>Critical value</th><td>3.84</td><td>5.99</td><td>7.81</td><td>9.49</td></tr></table>
<p>&chi;<sup>2</sup> &lt; critical value: <b>fail to reject</b> H<sub>0</sub> (the difference is due to chance). &chi;<sup>2</sup> &ge; critical value: <b>reject</b> H<sub>0</sub>.</p>"""),
("Mnemonics", """<ul><li><b>&ldquo;Segregation = Separate&rdquo;</b>: both start with S, and the alleles of one gene separate.</li>
<li><b>&ldquo;9-3-3-1, dihybrid fun&rdquo;</b>: the F<sub>2</sub> dihybrid ratio.</li>
<li><b>&ldquo;AND multiplies, OR adds&rdquo;</b>.</li></ul>"""),
("Exam traps", """<ul><li>&ldquo;Dominant&rdquo; does <b>not</b> mean common or better.</li><li>A 3 : 1 ratio is a <b>probability</b>; small families rarely match it exactly.</li>
<li>&ldquo;Fail to reject&rdquo; is not the same as &ldquo;prove&rdquo; the null hypothesis.</li><li>The test-cross parent is always <b>homozygous recessive</b>.</li></ul>"""),
("Evolution link (EVO)", """<p>All organisms use DNA (or RNA), essentially the same genetic code, and conserved processes such as replication, transcription, translation and glycolysis. Mendel's laws apply to all sexually reproducing eukaryotes. Together these are evidence of <b>common ancestry</b>.</p>"""),
]

COMPARE = [
dict(title="Genotype vs Phenotype", cols=["Genotype", "Phenotype"], rows=[
 ("Definition", "The combination of alleles an organism carries", "The observable or measurable traits"),
 ("Example", "<i>Pp</i>", "Purple flowers"),
 ("Determined by", "The alleles inherited from the parents", "The genotype interacting with the environment"),
 ("How to find it", "Crosses (test cross), pedigrees, DNA sequencing", "Direct observation or measurement"),
 ("One-to-one?", "One genotype can give different phenotypes in different environments", "One phenotype (dominant) can come from two genotypes (<i>PP</i>, <i>Pp</i>)"),
], same=["Both describe the same individual for the same gene or trait.", "Both are used to report the results of crosses (genotypic and phenotypic ratios)."],
 note="A purple-flowered plant does not tell you its genotype. Only a recessive phenotype reveals the genotype (<i>pp</i>) directly."),
dict(title="Law of Segregation vs Law of Independent Assortment", cols=["Segregation", "Independent assortment"], rows=[
 ("Statement", "The two alleles of one gene separate into different gametes", "Alleles of different genes sort into gametes independently"),
 ("Number of genes", "One", "Two or more, on different chromosomes (or far apart on one)"),
 ("Meiotic basis", "Homologous chromosomes separate in anaphase I", "Homologous pairs orient randomly in metaphase I"),
 ("Evidence in crosses", "3 : 1 F<sub>2</sub> ratio; 1 : 1 test cross", "9 : 3 : 3 : 1 F<sub>2</sub> ratio; 1 : 1 : 1 : 1 test cross"),
 ("Exception", "None for normal meiosis (nondisjunction is an error)", "Linked genes close together on the same chromosome"),
], same=["Both were deduced by Mendel from pea crosses before chromosomes were known.", "Both are explained by the behaviour of chromosomes in meiosis I.", "Both apply to all sexually reproducing eukaryotes."]),
dict(title="Monohybrid vs Dihybrid vs Test Cross", cols=["Monohybrid", "Dihybrid", "Test cross"], rows=[
 ("Genes followed", "1", "2", "1 or more"),
 ("Typical parents", "<i>Aa</i> &times; <i>Aa</i>", "<i>AaBb</i> &times; <i>AaBb</i>", "Unknown dominant &times; homozygous recessive"),
 ("Gametes per parent", "2 types", "4 types", "Recessive parent: 1 type"),
 ("Punnett square", "2 &times; 2 (4 boxes)", "4 &times; 4 (16 boxes)", "Usually 2 &times; 1 or 4 &times; 1"),
 ("Expected F<sub>2</sub> / offspring ratio", "3 : 1", "9 : 3 : 3 : 1", "All dominant (if <i>AA</i>) or 1 : 1 (if <i>Aa</i>)"),
 ("Main purpose", "Show segregation", "Show independent assortment", "Find an unknown genotype"),
], same=["All rely on segregation of alleles into gametes and random fertilization.", "All can be solved with Punnett squares or with probability rules."]),
dict(title="Product Rule vs Sum Rule", cols=["Product rule", "Sum rule"], rows=[
 ("Key word", "AND", "OR"),
 ("Operation", "Multiply probabilities", "Add probabilities"),
 ("Applies to", "Independent events happening together", "Mutually exclusive ways of getting one outcome"),
 ("Genetics example", "P(<i>aabb</i>) from <i>AaBb</i> &times; <i>AaBb</i> = &frac14; &times; &frac14; = 1/16", "P(heterozygote) from <i>Aa</i> &times; <i>Aa</i> = &frac14; (<i>A</i> from mother, <i>a</i> from father) + &frac14; (<i>a</i> from mother, <i>A</i> from father) = &frac12;"),
 ("Result vs parts", "Smaller than each part", "Larger than each part"),
], same=["Both give probabilities between 0 and 1.", "Both are often used together, e.g. P(exactly one of two children affected) = (&frac14; &times; &frac34;) + (&frac34; &times; &frac14;) = 3/8."]),
dict(title="Autosomal Dominant vs Autosomal Recessive Pedigrees", cols=["Autosomal dominant", "Autosomal recessive"], rows=[
 ("Affected genotypes", "<i>AA</i> or <i>Aa</i>", "<i>aa</i> only"),
 ("Generations", "Appears in every generation", "Often skips generations"),
 ("Key clue", "Two affected parents can have an unaffected child", "Two unaffected parents can have an affected child"),
 ("Parents of an affected child", "At least one parent is affected", "Parents are often unaffected carriers (<i>Aa</i>)"),
 ("Human examples", "Huntington's disease, achondroplasia", "Cystic fibrosis, sickle-cell disease, Tay-Sachs disease"),
], same=["Males and females are affected at about the same frequency.", "Either sex can pass the allele to sons and daughters.", "Both follow Mendel's law of segregation."]),
]

VISUAL = [
dict(title="Analyze the pedigree", img="rv2_pedigree.svg", width="70%", lines=2,
 intro="The pedigree shows a rare inherited condition in one family. Shaded symbols are affected individuals.",
 qs=["Identify the most likely mode of inheritance. Give <b>two</b> pieces of evidence from the pedigree.",
     "Give the genotypes of I-1 and I-2 (use <i>A</i>/<i>a</i>).", "Calculate the probability that II-2 is a carrier.",
     "Give the genotypes of II-3 and II-4, and explain how you know.", "II-3 and II-4 plan another child. Calculate the probability that the child is an affected girl."],
 ans=["<b>Autosomal recessive.</b> (1) Unaffected parents I-1 and I-2 have an affected daughter (II-1), so the allele is recessive. (2) An affected daughter (II-1) has an unaffected father, which rules out X-linked recessive inheritance. The same pattern appears again with II-3 &times; II-4 and III-2.",
      "Both are <b><i>Aa</i></b> (carriers): unaffected, but each passed an <i>a</i> allele to II-1.",
      "II-2 is unaffected, so <i>aa</i> is excluded. Of the remaining outcomes (<i>AA</i>, <i>Aa</i>, <i>aA</i>), 2 of 3 are carriers: <b>2/3</b>.",
      "Both are <b><i>Aa</i></b>. They are unaffected, yet their son III-2 is <i>aa</i>, so each must have given him an <i>a</i>.",
      "P(<i>aa</i>) &times; P(girl) = &frac14; &times; &frac12; = <b>1/8</b>."]),
dict(title="Complete the dihybrid Punnett square", html=_pun(), lines=1, newpage=True,
 intro="Genes <i>A</i> (purple flower, dominant to white) and <i>B</i> (tall, dominant to dwarf) assort independently. Four boxes are blank.",
 qs=["Write the genotype that belongs in boxes 1, 2, 3 and 4.", "Give the expected phenotypic ratio of the offspring.",
     "What fraction of offspring are purple and dwarf?", "What fraction of offspring are true-breeding (homozygous) for both genes?",
     "Use the product rule to check your answer to question 3."],
 ans=["1 = <i>AaBb</i>; 2 = <i>Aabb</i>; 3 = <i>aaBB</i>; 4 = <i>aabb</i>.",
      "9 purple tall : 3 purple dwarf : 3 white tall : 1 white dwarf.",
      "<i>A_bb</i> = <b>3/16</b>.", "<i>AABB</i>, <i>AAbb</i>, <i>aaBB</i>, <i>aabb</i> = <b>4/16 = 1/4</b>.",
      "P(<i>A_</i>) &times; P(<i>bb</i>) = &frac34; &times; &frac14; = 3/16. &#10003;"]),
]

LEVELS = [
("Foundation", "Recall and simple calculation", [
 dict(q="Distinguish between an <i>allele</i> and a <i>gene</i>.", lines=1, sol="A gene is a DNA sequence at a particular locus that codes for a product (a trait). An allele is one of the alternative versions of that gene, e.g. <i>P</i> (purple) and <i>p</i> (white)."),
 dict(q="List the gametes that a plant with genotype <i>Pp</i> can produce, and the fraction of each.", lines=1, sol="&frac12; <i>P</i> and &frac12; <i>p</i> (law of segregation)."),
 dict(q="Give the expected phenotypic ratio from <i>Pp</i> &times; <i>pp</i>.", lines=1, sol="1 purple : 1 white (&frac12; <i>Pp</i>, &frac12; <i>pp</i>)."),
 dict(q="Two heterozygous parents (<i>Aa</i> &times; <i>Aa</i>) have a child. What is the probability the child is homozygous recessive?", lines=1, sol="&frac12; <i>a</i> &times; &frac12; <i>a</i> = <b>&frac14;</b>."),
 dict(q="What is a <i>test cross</i>, and why is the tester always homozygous recessive?", lines=2, sol="A cross between an individual with the dominant phenotype (unknown genotype) and a homozygous recessive individual. The tester can only give recessive alleles, so the offspring phenotypes show directly which alleles the unknown parent's gametes carried."),
 dict(q="In the F<sub>2</sub> of a dihybrid cross (<i>AaBb</i> &times; <i>AaBb</i>), what fraction show both recessive traits?", lines=1, sol="&frac14; &times; &frac14; = <b>1/16</b>."),
 dict(q="Name the stage of meiosis that is the physical basis of Mendel's law of segregation.", lines=1, sol="<b>Anaphase I</b>, when homologous chromosomes (carrying the two alleles) separate."),
 dict(q="Give the degrees of freedom and the critical value (p = 0.05) for a chi-square test of a 9 : 3 : 3 : 1 ratio.", lines=1, sol="4 classes &minus; 1 = <b>df 3</b>; critical value = <b>7.81</b>."),
]),
("Application", "Multi-step problems", [
 dict(q="For <i>AaBbCc</i> &times; <i>AaBbCc</i> (unlinked genes), calculate the probability of an offspring that shows the dominant phenotype for <i>A</i> and <i>B</i> and the recessive phenotype for <i>C</i>.", lines=2,
  sol="Use the fork method. P(<i>A_</i>) = &frac34;, P(<i>B_</i>) = &frac34;, P(<i>cc</i>) = &frac14;. Product rule: &frac34; &times; &frac34; &times; &frac14; = <b>9/64</b>."),
 dict(q="For <i>AaBbCcDd</i> &times; <i>AaBbCcDd</i>, how many different gamete types can each parent make, and what is the probability of an <i>AABBCCDD</i> offspring?", lines=2,
  sol="Each parent makes 2<sup>4</sup> = <b>16</b> gamete types. P(<i>AA</i>) = &frac14; for each gene, so (&frac14;)<sup>4</sup> = <b>1/256</b>."),
 dict(q="A tall pea plant is test-crossed. The offspring are 52 tall and 48 dwarf. Give the genotype of the tall parent and explain.", lines=2,
  sol="<b><i>Tt</i></b>. The tester (<i>tt</i>) gives only <i>t</i>, so dwarf offspring (<i>tt</i>) must have received <i>t</i> from the tall parent. The approximately 1 : 1 ratio matches a heterozygote making &frac12; <i>T</i> and &frac12; <i>t</i> gametes."),
 dict(q="Both parents are carriers of cystic fibrosis (autosomal recessive). They plan two children. Calculate the probability that <b>exactly one</b> child is affected.", lines=3,
  sol="Two orders are possible: (affected, unaffected) or (unaffected, affected). Each order: &frac14; &times; &frac34; = 3/16. Sum rule: 3/16 + 3/16 = <b>6/16 = 3/8</b>."),
 dict(q="Two parents who both have a trait have a child without it. Is the trait dominant or recessive? Give each parent's genotype and the probability that their next child is unaffected.", lines=2,
  sol="<b>Dominant</b>: the unaffected child is <i>aa</i>, so each affected parent must be <i>Aa</i>. P(next child <i>aa</i>) = <b>&frac14;</b>."),
 dict(q="Mendel's F<sub>2</sub> dihybrid seed data were 315 round yellow, 108 round green, 101 wrinkled yellow and 32 wrinkled green (total 556). Calculate &chi;<sup>2</sup> for a 9 : 3 : 3 : 1 hypothesis and state your conclusion.", lines=4,
  sol="Expected: 556 &times; 9/16 = 312.75; &times; 3/16 = 104.25; 104.25; &times; 1/16 = 34.75.<br>&chi;<sup>2</sup> = 2.25<sup>2</sup>/312.75 + 3.75<sup>2</sup>/104.25 + 3.25<sup>2</sup>/104.25 + 2.75<sup>2</sup>/34.75 = 0.016 + 0.135 + 0.101 + 0.218 = <b>0.47</b>.<br>df = 3, critical value 7.81. 0.47 &lt; 7.81, so we <b>fail to reject</b> H<sub>0</sub>. The data fit independent assortment; the deviations are due to chance."),
]),
("AP Exam Level", "Data analysis, experimental design and justification: free-response style", [
 dict(q="""A student test-crosses a fruit fly heterozygous for two genes (<i>GgWw</i>: grey body, normal wings) with a <i>ggww</i> fly (black body, vestigial wings). The offspring are:
<table class="t data" style="margin:.06in auto"><thead><tr><th>Phenotype</th><th>Grey, normal</th><th>Black, vestigial</th><th>Grey, vestigial</th><th>Black, normal</th></tr></thead>
<tbody><tr><td>Observed</td><td>148</td><td>152</td><td>47</td><td>53</td></tr></tbody></table>
<ol type="a" class="sub"><li><b>State</b> the null hypothesis and the expected number in each class.</li><li><b>Calculate</b> the chi-square value. Show your work.</li>
<li><b>Determine</b> whether the null hypothesis is rejected (p = 0.05).</li><li><b>Propose</b> a biological explanation for the results.</li></ol>""", lines=6,
  sol="""(a) H<sub>0</sub>: the two genes assort independently, so a 1 : 1 : 1 : 1 ratio is expected. With 400 offspring, <b>100</b> are expected in each class.<br>
(b) &chi;<sup>2</sup> = (48<sup>2</sup> + 52<sup>2</sup> + 53<sup>2</sup> + 47<sup>2</sup>)/100 = (2304 + 2704 + 2809 + 2209)/100 = <b>100.26</b>.<br>
(c) df = 3, critical value = 7.81. 100.26 &gt; 7.81, so H<sub>0</sub> is <b>rejected</b>: the deviation is not due to chance.<br>
(d) The genes are probably <b>linked</b> (close together on the same chromosome). The parental combinations (grey normal, black vestigial) are far more common than the recombinant ones, which form only when crossing over occurs between the loci. Recombination frequency = 100/400 = 25%. (See Lesson 3.)"""),
 dict(q="""A man and a woman are both unaffected, but each has a sibling with cystic fibrosis (CF, autosomal recessive). Neither has been tested.
<ol type="a" class="sub"><li><b>Calculate</b> the probability that the man is a carrier. <b>Explain</b> your reasoning.</li>
<li><b>Calculate</b> the probability that their first child has CF.</li>
<li>Their first child has CF. <b>Calculate</b> the probability that their second child has CF, and <b>explain</b> why it differs from (b).</li></ol>""", lines=5,
  sol="""(a) His affected sibling is <i>aa</i>, so both his parents are <i>Aa</i>. He is unaffected, so his genotype is <i>AA</i> or <i>Aa</i> in a 1 : 2 ratio: P(carrier) = <b>2/3</b>.<br>
(b) P(man carrier) &times; P(woman carrier) &times; P(<i>aa</i> | both carriers) = 2/3 &times; 2/3 &times; 1/4 = <b>1/9</b>.<br>
(c) An affected child proves that <b>both parents are carriers</b>, so the uncertainty is gone. Each child is an independent event: P = <b>1/4</b>."""),
 dict(q="""A gardener owns a purple-flowered pea plant and wants to know whether it is <i>PP</i> or <i>Pp</i>. White (<i>pp</i>) and purple plants are available.
<ol type="a" class="sub"><li><b>Design</b> a cross that will determine the genotype.</li><li><b>Predict</b> the results for each possible genotype.</li>
<li>The cross produces 3 offspring, all purple. <b>Evaluate</b> whether this is enough evidence to conclude the plant is <i>PP</i>.</li>
<li>The same genetic code is used to translate <i>P</i>-gene mRNA in peas and human mRNA in people. <b>Explain</b> what this shared feature indicates.</li></ol>""", lines=5,
  sol="""(a) A <b>test cross</b>: cross the purple plant with a white (<i>pp</i>) plant and score many offspring.<br>
(b) If <i>PP</i>: all offspring purple (<i>Pp</i>). If <i>Pp</i>: about 1 purple : 1 white.<br>
(c) <b>Not enough.</b> Even if the plant is <i>Pp</i>, P(3 purple in a row) = (&frac12;)<sup>3</sup> = 1/8, which is not unlikely. A larger sample is needed; with 10 purple offspring, (&frac12;)<sup>10</sup> &lt; 0.001.<br>
(d) The genetic code is nearly universal, so peas and humans inherited it from a <b>common ancestor</b>. This shared, conserved feature is evidence of common ancestry of all life."""),
]),
]

CARDS = [
("Allele", "One of the alternative versions of a gene (e.g. <i>P</i> or <i>p</i>)."),
("Genotype vs phenotype", "Genotype = allele combination (<i>Pp</i>). Phenotype = observable trait (purple)."),
("Homozygous vs heterozygous", "Homozygous: two identical alleles (<i>PP</i>, <i>pp</i>). Heterozygous: two different alleles (<i>Pp</i>)."),
("Law of segregation", "The two alleles of a gene separate into different gametes (anaphase I)."),
("Law of independent assortment", "Alleles of genes on different chromosomes sort independently (metaphase I)."),
("Monohybrid F<sub>2</sub> ratios", "Phenotype 3 : 1; genotype 1 <i>AA</i> : 2 <i>Aa</i> : 1 <i>aa</i>."),
("Dihybrid F<sub>2</sub> ratio", "9 : 3 : 3 : 1."),
("Test cross", "Unknown dominant &times; homozygous recessive. All dominant offspring &rarr; <i>AA</i>; 1 : 1 &rarr; <i>Aa</i>."),
("Product rule", "AND: multiply probabilities of independent events."),
("Sum rule", "OR: add probabilities of mutually exclusive outcomes."),
("P(<i>aabbcc</i>) from <i>AaBbCc</i> &times; <i>AaBbCc</i>", "(&frac14;)<sup>3</sup> = 1/64."),
("Gamete types from <i>AaBbCc</i>", "2<sup>3</sup> = 8."),
("True-breeding", "Homozygous; it produces offspring with the same phenotype generation after generation."),
("Pedigree: unaffected parents, affected child", "The trait is recessive."),
("Pedigree: affected parents, unaffected child", "The trait is dominant."),
("Carrier", "A heterozygote that carries a recessive allele but does not show the trait."),
("P(unaffected sibling of an affected child is a carrier)", "2/3 (both parents <i>Aa</i>; <i>aa</i> excluded)."),
("Chi-square formula", "&chi;<sup>2</sup> = &Sigma;(o &minus; e)<sup>2</sup>/e; df = classes &minus; 1."),
("Chi-square critical values (p = 0.05)", "df 1 = 3.84; df 2 = 5.99; df 3 = 7.81."),
("&chi;<sup>2</sup> below the critical value means&hellip;", "Fail to reject H<sub>0</sub>: the deviation is due to chance."),
("Why do small families not match 3 : 1?", "Each birth is an independent chance event; ratios appear only in large samples."),
("Evidence of common ancestry (Topic 5.3)", "Shared DNA/RNA, a nearly universal genetic code, and conserved metabolic pathways."),
("Dominant means common?", "No. Dominance describes how alleles interact in a heterozygote, not how frequent they are."),
("Fork (branch) method", "Solve each gene as a monohybrid cross, then multiply the probabilities."),
]
