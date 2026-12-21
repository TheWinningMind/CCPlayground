LESSON = 3
TOPICS = "5.4"
TITLE = "Non-Mendelian Genetics"

X = lambda a: f"X<sup><i>{a}</i></sup>" if a else "Y"

CAN = [
    "Recognise when observed ratios differ significantly from Mendelian predictions (chi-square) and suggest why.",
    "Solve crosses involving incomplete dominance, codominance and multiple alleles (ABO blood groups).",
    "Solve X-linked crosses, and explain why X-linked recessive traits are more common in males.",
    "Identify X-linked recessive inheritance in a pedigree and rule out other patterns with evidence.",
    "Calculate recombination frequency from cross data and use it to build a linkage map.",
    "Explain how polygenic inheritance produces continuous variation (a bell-shaped distribution).",
    "Explain non-nuclear (mitochondrial and chloroplast) inheritance and why it is maternal in most organisms.",
]

CHEAT = [
("Why &ldquo;non-Mendelian&rdquo;?", """<p>The observed ratios differ <b>significantly</b> from 3 : 1, 9 : 3 : 3 : 1 or 1 : 1 (shown by a chi-square test). Mendel's laws still operate; the genes simply interact or are located differently than he assumed.</p>"""),
("Allele interactions (one gene)", """<ul><li><b>Incomplete dominance</b>: the heterozygote is <b>intermediate</b>. Red &times; white &rarr; pink; F<sub>2</sub> 1 : 2 : 1 (genotype ratio = phenotype ratio).</li>
<li><b>Codominance</b>: <b>both</b> alleles are fully expressed. Roan cattle; type AB blood.</li>
<li><b>Multiple alleles</b>: more than two alleles in the <b>population</b>. ABO: <i>I</i><sup>A</sup> = <i>I</i><sup>B</sup> &gt; <i>i</i>.</li></ul>"""),
("ABO blood types", """<table class="cs-t"><tr><th>Type</th><th>Genotypes</th><th>Antigen on RBC</th></tr>
<tr><td>A</td><td><i>I</i><sup>A</sup><i>I</i><sup>A</sup>, <i>I</i><sup>A</sup><i>i</i></td><td>A</td></tr><tr><td>B</td><td><i>I</i><sup>B</sup><i>I</i><sup>B</sup>, <i>I</i><sup>B</sup><i>i</i></td><td>B</td></tr>
<tr><td>AB</td><td><i>I</i><sup>A</sup><i>I</i><sup>B</sup></td><td>A and B</td></tr><tr><td>O</td><td><i>ii</i></td><td>neither</td></tr></table>"""),
("Sex-linked (X-linked) genes", """<ul><li>Males are <b>hemizygous</b> (XY): a single recessive X allele is expressed. That is why colour blindness and hemophilia are more common in males.</li>
<li>Fathers pass their X to <b>all daughters</b> and their Y to <b>all sons</b>, so there is <b>no father-to-son</b> X-linked transmission.</li>
<li>A carrier mother (X<sup><i>B</i></sup>X<sup><i>b</i></sup>) &times; normal father: &frac12; of sons affected, &frac12; of daughters carriers.</li>
<li>Always write X-linked genotypes with the chromosome: X<sup><i>b</i></sup>Y.</li></ul>"""),
("Linked genes and mapping", """<ul><li>Genes <b>close together on one chromosome</b> tend to be inherited together, so parental types are in excess.</li>
<li><b>Recombination frequency</b> = recombinant offspring &divide; total offspring &times; 100.</li>
<li><b>1% recombination = 1 map unit (centimorgan).</b> The farther apart two genes are, the more often crossing over separates them.</li>
<li>Build a map by fitting the distances together: if A&ndash;B = 8, B&ndash;C = 14 and A&ndash;C = 22, the order is A&ndash;B&ndash;C.</li></ul>"""),
("Polygenic inheritance", """<p>Many genes each add a small effect (<b>additive</b>): height, skin colour. The result is <b>continuous variation</b> with a bell-shaped curve. <i>AaBbCc</i> &times; <i>AaBbCc</i> gives 7 phenotype classes (0&ndash;6 dominant alleles) in a 1 : 6 : 15 : 20 : 15 : 6 : 1 ratio.</p>"""),
("Non-nuclear inheritance", """<ul><li>Mitochondria and chloroplasts have their own DNA and are passed on in the <b>cytoplasm of the egg</b>.</li>
<li>Result: <b>maternal inheritance</b>. An affected mother passes the trait to all of her children; an affected father passes it to none.</li>
<li>Ratios do not follow Mendel, because no segregation by meiosis is involved.</li></ul>"""),
("Mnemonics", """<ul><li><b>&ldquo;InCOMPLETE = in-between; CO = BOTH&rdquo;</b>.</li>
<li><b>&ldquo;Mom gives the Mito&rdquo;</b>.</li><li><b>&ldquo;Dad's X goes to his daughters&rdquo;</b>.</li></ul>"""),
("Exam traps", """<ul><li>Incomplete dominance is <b>not</b> blending: the parental phenotypes reappear in the F<sub>2</sub>.</li>
<li>Multiple alleles: each <b>person</b> still has only two.</li>
<li>Linked genes are not the same as sex-linked genes.</li>
<li>Map units are <b>relative</b> distances, not exact numbers of base pairs.</li></ul>"""),
]

COMPARE = [
dict(title="Incomplete Dominance vs Codominance", cols=["Incomplete dominance", "Codominance"], rows=[
 ("Heterozygote phenotype", "Intermediate (a blend of the two)", "Both parental phenotypes, fully and separately"),
 ("Example", "Red &times; white snapdragon &rarr; pink", "Red &times; white cattle &rarr; roan (red and white hairs); type AB blood"),
 ("Molecular reason", "One functional allele makes about half the product (e.g. half the pigment)", "Each allele makes its own distinct product (A and B antigens)"),
 ("Notation", "<i>C</i><sup>R</sup><i>C</i><sup>W</sup> (superscripts, no lower case)", "<i>I</i><sup>A</sup><i>I</i><sup>B</sup>, <i>C</i><sup>R</sup><i>C</i><sup>W</sup>"),
], same=["The heterozygote has a <b>third</b>, distinct phenotype.", "Monohybrid F<sub>2</sub> ratio is 1 : 2 : 1 for both genotype and phenotype.", "Both still follow the law of segregation."],
 note="&ldquo;Pink proves blending inheritance&rdquo; is wrong: crossing two pink plants gives red, pink and white again."),
dict(title="Multiple Alleles vs Polygenic Inheritance", cols=["Multiple alleles", "Polygenic inheritance"], rows=[
 ("Number of genes", "One gene", "Two or more genes"),
 ("Number of alleles", "Three or more in the population (two per individual)", "Often two per gene, with effects that add up"),
 ("Type of variation", "Discrete categories", "Continuous (bell-shaped) range"),
 ("Example", "ABO blood types (<i>I</i><sup>A</sup>, <i>I</i><sup>B</sup>, <i>i</i>)", "Human height, skin colour, grain colour in wheat"),
 ("Environment's role", "Usually small", "Usually large (nutrition, sunlight)"),
], same=["Both produce more than two phenotypes in a population.", "In both, each diploid individual carries just two alleles per gene."]),
dict(title="Linked Genes vs Unlinked Genes", cols=["Linked genes", "Unlinked genes"], rows=[
 ("Location", "Close together on the same chromosome", "On different chromosomes (or far apart on one)"),
 ("Assortment", "Tend to be inherited together", "Assort independently"),
 ("Dihybrid test-cross result", "Parental types much more common than recombinants", "1 : 1 : 1 : 1"),
 ("Source of recombinants", "Crossing over between the loci (prophase I)", "Independent assortment (metaphase I)"),
 ("Recombination frequency", "Less than 50%", "About 50%"),
], same=["Both can produce recombinant gametes.", "Both obey the law of segregation for each gene."],
 note="A significant chi-square result for a 1 : 1 : 1 : 1 test cross, with too many parental types, is the classic sign of linkage."),
dict(title="X-Linked Recessive vs Autosomal Recessive", cols=["X-linked recessive", "Autosomal recessive"], rows=[
 ("Gene location", "X chromosome", "One of the 22 autosomes"),
 ("Who is affected more?", "Males (hemizygous: one copy is enough)", "Males and females equally"),
 ("Affected genotypes", "X<sup><i>a</i></sup>Y, X<sup><i>a</i></sup>X<sup><i>a</i></sup>", "<i>aa</i>"),
 ("Father-to-son transmission", "Never (sons get their father's Y)", "Possible"),
 ("Typical pedigree", "Affected grandfather &rarr; carrier daughter &rarr; affected grandson", "Unaffected carrier parents have an affected child of either sex"),
 ("Examples", "Red-green colour blindness, hemophilia A, Duchenne muscular dystrophy", "Cystic fibrosis, sickle-cell disease"),
], same=["Both need no dominant allele present for the trait to show.", "Both can skip generations through carriers.", "Unaffected heterozygous females are carriers in both."]),
dict(title="Nuclear vs Non-Nuclear (Mitochondrial) Inheritance", cols=["Nuclear genes", "Mitochondrial / chloroplast genes"], rows=[
 ("Location", "Chromosomes in the nucleus", "Circular DNA inside mitochondria or chloroplasts"),
 ("Inherited from", "Both parents (one allele each)", "Mother only in most animals and plants (egg cytoplasm)"),
 ("Distribution to gametes", "Segregation in meiosis", "Random sharing of organelles at cytokinesis"),
 ("Ratios", "Mendelian (or modified Mendelian)", "Non-Mendelian; all offspring of an affected mother can be affected"),
 ("Example", "Cystic fibrosis", "Leber's hereditary optic neuropathy; leaf variegation in plants"),
], same=["Both are DNA that encodes proteins needed for the cell to function.", "Both can mutate and pass the mutation to the next generation."]),
]

VISUAL = [
dict(title="Analyze an X-linked pedigree", img="rv3_pedigree.svg", width="70%", lines=2,
 intro="The pedigree follows red-green colour blindness in two related families. Shaded symbols are affected.",
 qs=["Identify the mode of inheritance and give <b>two</b> pieces of supporting evidence.",
     "Give the genotype of II-1 and explain how you know it with certainty.",
     "Calculate the probability that III-2 is a carrier.", "State the probability that III-4 is a carrier. Explain.",
     "II-1 and II-3 plan a fourth child. Calculate the probability that the child is a colour-blind son."],
 ans=["<b>X-linked recessive.</b> (1) Only males are affected. (2) The trait passes from affected grandfather I-1 through his unaffected daughter II-1 to his grandson III-1, skipping a generation through a carrier female. (3) There is no father-to-son transmission. It cannot be Y-linked: III-1 is affected but his father II-3 is not.",
      "X<sup><i>B</i></sup>X<sup><i>b</i></sup>. She received her father's only X, which carries <i>b</i>, and she is unaffected, so her other X must carry <i>B</i>. Her affected son III-1 confirms it.",
      "III-2 receives X<sup><i>B</i></sup> from her father and either X from her mother: P(X<sup><i>b</i></sup>) = <b>&frac12;</b>.",
      "<b>1 (100%).</b> Her father II-5 is X<sup><i>b</i></sup>Y and every daughter receives her father's X.",
      "P(son) &times; P(son receives X<sup><i>b</i></sup>) = &frac12; &times; &frac12; = <b>&frac14;</b>. (For a child already known to be a son: &frac12;.)"]),
dict(title="Build a linkage map", img="rv3_map.svg", width="96%", lines=2, newpage=True,
 intro="""Recombination frequencies were measured in test crosses between pairs of genes on one chromosome:
<table class="t data" style="margin:.06in auto;font-size:9.6pt"><thead><tr><th>Gene pair</th><th>A&ndash;B</th><th>B&ndash;C</th><th>A&ndash;C</th><th>A&ndash;D</th><th>B&ndash;D</th></tr></thead>
<tbody><tr><td>Recombination (%)</td><td>8</td><td>14</td><td>22</td><td>5</td><td>3</td></tr></tbody></table>""",
 qs=["Determine the order of the four genes and mark genes B, C and D on the ruler above.",
     "Identify the two genes most likely to be inherited together. Justify your answer.",
     "Explain why recombination frequency increases as the distance between two genes increases.",
     "Predict the percentage of recombinant offspring from a test cross of an <i>AaCc</i> fly (with <i>A</i> and <i>C</i> on the same homolog) and an <i>aacc</i> fly."],
 ans=["Order <b>A &ndash; D &ndash; B &ndash; C</b>: A at 0, D at 5, B at 8, C at 22 map units. Checks: A&ndash;D (5) + D&ndash;B (3) = A&ndash;B (8); A&ndash;B (8) + B&ndash;C (14) = A&ndash;C (22).",
      "<b>D and B</b>: the lowest recombination frequency (3%), so they are closest together and a crossover between them is least likely.",
      "Crossing over can occur at many points along the chromosome. The longer the stretch between two loci, the more likely a crossover will fall between them in prophase I and separate their alleles onto different chromatids.",
      "<b>22%</b> recombinants (11% <i>Aacc</i> and 11% <i>aaCc</i>); 78% parental types (39% <i>AaCc</i>, 39% <i>aacc</i>)."]),
]

LEVELS = [
("Foundation", "Recall and simple calculation", [
 dict(q="Red snapdragons (<i>C</i><sup>R</sup><i>C</i><sup>R</sup>) are crossed with white (<i>C</i><sup>W</sup><i>C</i><sup>W</sup>), giving pink F<sub>1</sub>. Give the F<sub>2</sub> phenotypic ratio.", lines=1, sol="1 red : 2 pink : 1 white."),
 dict(q="Define <i>codominance</i> and give one example.", lines=1, sol="Both alleles are fully and separately expressed in the heterozygote, e.g. AB blood type (A and B antigens) or roan cattle (red and white hairs)."),
 dict(q="Give all possible blood types of children of an <i>I</i><sup>A</sup><i>i</i> &times; <i>I</i><sup>B</sup><i>i</i> couple, with their probabilities.", lines=1, sol="A, B, AB and O, each <b>&frac14;</b>."),
 dict(q="Explain why a male needs only one recessive allele to show an X-linked recessive trait.", lines=1, sol="Males are hemizygous (XY): there is no second X to carry a dominant allele, so the single recessive allele is expressed."),
 dict(q="A carrier woman (X<sup><i>H</i></sup>X<sup><i>h</i></sup>) and an unaffected man have a son. What is the probability the son has hemophilia?", lines=1, sol="The son gets his X from his mother: <b>&frac12;</b>."),
 dict(q="Out of 1,000 test-cross offspring, 170 are recombinant. What is the map distance between the genes?", lines=1, sol="170/1000 &times; 100 = 17% = <b>17 map units</b>."),
 dict(q="Describe the expected shape of the distribution of a polygenic trait in a large population.", lines=1, sol="A continuous, bell-shaped (normal) distribution: most individuals are intermediate, with few at the extremes."),
 dict(q="From which parent do humans inherit mitochondrial DNA, and why?", lines=1, sol="From the <b>mother</b>. Mitochondria are passed on in the egg's cytoplasm; sperm mitochondria are not normally passed on."),
]),
("Application", "Multi-step problems", [
 dict(q="A colour-blind man (X<sup><i>b</i></sup>Y) and a carrier woman (X<sup><i>B</i></sup>X<sup><i>b</i></sup>) have children. Give (a) the probability that a daughter is colour-blind and (b) the probability that any child is colour-blind.", lines=2,
  sol="Daughters get X<sup><i>b</i></sup> from their father and X<sup><i>B</i></sup> or X<sup><i>b</i></sup> from their mother: (a) <b>&frac12;</b>. Sons: &frac12; affected. (b) Every child has a &frac12; chance whatever its sex: <b>&frac12;</b>."),
 dict(q="A child has type O blood and the mother has type A. A man with type AB blood is named as the father. Could he be the biological father? Explain.", lines=2,
  sol="<b>No.</b> A type O child is <i>ii</i> and must get an <i>i</i> from each parent. An AB man (<i>I</i><sup>A</sup><i>I</i><sup>B</sup>) has no <i>i</i> allele to pass on."),
 dict(q="Two roan cattle are crossed (red <i>C</i><sup>R</sup> and white <i>C</i><sup>W</sup> are codominant). Of 40 calves, how many are expected to be red, roan and white?", lines=2,
  sol="1 : 2 : 1, so <b>10 red, 20 roan, 10 white</b>."),
 dict(q="A dihybrid fly <i>AaBb</i> (with <i>A</i> and <i>B</i> on the same homolog) is test-crossed. The offspring are <i>AaBb</i> 420, <i>aabb</i> 380, <i>Aabb</i> 105, <i>aaBb</i> 95. Calculate the map distance between A and B.", lines=2,
  sol="Recombinants (<i>Aabb</i> and <i>aaBb</i>) = 200 of 1,000 = 20%, so the genes are <b>20 map units</b> apart."),
 dict(q="Skin colour is controlled by three additive genes. For <i>AaBbCc</i> &times; <i>AaBbCc</i>, what fraction of offspring have six dominant alleles, and how many phenotypic classes are possible?", lines=2,
  sol="P(<i>AABBCC</i>) = (&frac14;)<sup>3</sup> = <b>1/64</b>. There are <b>7</b> classes (0 to 6 dominant alleles)."),
 dict(q="A woman with a mitochondrial disease marries an unaffected man. Predict the phenotypes of their children. What would you predict if the father were the affected parent instead?", lines=2,
  sol="Affected mother: <b>all</b> children may inherit the mutant mitochondria (severity can vary with the proportion of mutant mitochondria). Affected father only: <b>none</b> of the children, because sperm do not pass on mitochondria."),
]),
("AP Exam Level", "Data analysis, experimental design and justification: free-response style", [
 dict(q="""In fruit flies, red eyes (<i>R</i>) are dominant to white (<i>r</i>). A researcher performs reciprocal crosses using true-breeding flies:
<table class="t data" style="margin:.06in auto"><thead><tr><th>Cross</th><th>F<sub>1</sub> females</th><th>F<sub>1</sub> males</th></tr></thead>
<tbody><tr><td>1. Red female &times; white male</td><td>all red</td><td>all red</td></tr><tr><td>2. White female &times; red male</td><td>all red</td><td>all white</td></tr></tbody></table>
<ol type="a" class="sub"><li><b>Identify</b> the pattern of inheritance and <b>justify</b> it using the data.</li><li><b>Give</b> the genotypes of the parents in cross 2.</li>
<li><b>Predict</b> the phenotypes and proportions of the F<sub>2</sub> from cross 1 (F<sub>1</sub> &times; F<sub>1</sub>).</li><li><b>Explain</b> why the reciprocal crosses give different results, whereas they would not for an autosomal gene.</li></ol>""", lines=6,
  sol="""(a) <b>X-linked recessive.</b> The reciprocal crosses give different results, and in cross 2 the phenotypes match the sex: all sons are white like their mother, all daughters red.<br>
(b) White female X<sup><i>r</i></sup>X<sup><i>r</i></sup> &times; red male X<sup><i>R</i></sup>Y.<br>
(c) F<sub>1</sub>: X<sup><i>R</i></sup>X<sup><i>r</i></sup> &times; X<sup><i>R</i></sup>Y. F<sub>2</sub>: all females red (&frac12; X<sup><i>R</i></sup>X<sup><i>R</i></sup>, &frac12; X<sup><i>R</i></sup>X<sup><i>r</i></sup>); males &frac12; red, &frac12; white. Overall 3 red : 1 white, with <b>all white-eyed flies male</b>.<br>
(d) Sons always get their X from their mother and their Y from their father. In cross 2, sons inherit only the mother's X<sup><i>r</i></sup>. For an autosomal gene each parent gives one allele to every child regardless of sex, so the reciprocal crosses would give identical results."""),
 dict(q="""Three genes on one plant chromosome were studied with test crosses: <i>P</i>&ndash;<i>Q</i> recombination 12%, <i>Q</i>&ndash;<i>R</i> 7%, <i>P</i>&ndash;<i>R</i> 19%.
<ol type="a" class="sub"><li><b>Construct</b> a linkage map showing gene order and distances.</li>
<li>A plant heterozygous <i>PpRr</i> (<i>P</i> and <i>R</i> on the same homolog) is test-crossed. <b>Calculate</b> the expected number of each offspring class out of 500.</li>
<li>A student claims the genes assort independently. <b>Describe</b> how a chi-square test of the test-cross data could evaluate the claim, and the result you would expect.</li>
<li><b>Explain</b> how crossing over in prophase I produces the recombinant offspring.</li></ol>""", lines=6,
  sol="""(a) <b>P &ndash; 12 &ndash; Q &ndash; 7 &ndash; R</b> (P to R = 19 = 12 + 7, so Q is in the middle).<br>
(b) Recombinants = 19% of 500 = 95: <i>Pprr</i> &asymp; 47&ndash;48 and <i>ppRr</i> &asymp; 47&ndash;48. Parentals = 405: <i>PpRr</i> &asymp; 202&ndash;203 and <i>pprr</i> &asymp; 202&ndash;203.<br>
(c) H<sub>0</sub>: independent assortment (1 : 1 : 1 : 1, expected 125 in each class). Calculate &chi;<sup>2</sup> = &Sigma;(o &minus; e)<sup>2</sup>/e with df = 3 and compare with 7.81. With about 203/203/48/48, &chi;<sup>2</sup> &asymp; 195 &gt; 7.81, so H<sub>0</sub> is <b>rejected</b> and the claim is not supported.<br>
(d) Non-sister chromatids of the homologs (<i>P R</i> and <i>p r</i>) exchange segments at a chiasma that lies between the two loci. This makes chromatids carrying <i>P r</i> and <i>p R</i>, which end up in recombinant gametes."""),
 dict(q="""Leaves of the four-o'clock plant can be green, white or variegated. The colour depends on chloroplasts. Reciprocal crosses gave:
<table class="t data" style="margin:.06in auto"><thead><tr><th>Seed (egg) parent</th><th>Pollen parent</th><th>Offspring</th></tr></thead>
<tbody><tr><td>Green</td><td>White</td><td>all green</td></tr><tr><td>White</td><td>Green</td><td>all white</td></tr><tr><td>Variegated</td><td>Green</td><td>green, white and variegated</td></tr></tbody></table>
<ol type="a" class="sub"><li><b>Identify</b> the pattern of inheritance and <b>justify</b> it with the data.</li><li><b>Explain</b> the cellular basis of the pattern.</li>
<li><b>Explain</b> why the offspring of the variegated seed parent do not show a fixed Mendelian ratio.</li></ol>""", lines=5,
  sol="""(a) <b>Non-nuclear (maternal, chloroplast) inheritance.</b> Offspring always look like the <b>seed (egg) parent</b>, whatever the pollen parent is; the reciprocal crosses give opposite results.<br>
(b) Chloroplasts and their DNA are in the cytoplasm. The egg supplies the zygote's cytoplasm and plastids, while pollen contributes almost no cytoplasm, so plastid genes are inherited from the mother.<br>
(c) A variegated plant's cells hold a mixture of normal and defective chloroplasts. These are shared out <b>randomly</b> when cells divide, not by meiotic segregation of homologous chromosomes. Each egg can get mostly green, mostly white or mixed plastids, so the proportions vary instead of following Mendelian ratios."""),
]),
]

CARDS = [
("Incomplete dominance", "The heterozygote is intermediate (red &times; white &rarr; pink); the F<sub>2</sub> is 1 : 2 : 1."),
("Codominance", "Both alleles are fully expressed (AB blood type; roan cattle)."),
("Multiple alleles", "Three or more alleles of one gene in a population (ABO: <i>I</i><sup>A</sup>, <i>I</i><sup>B</sup>, <i>i</i>)."),
("Type O blood genotype", "<i>ii</i>"),
("Type AB blood genotype", "<i>I</i><sup>A</sup><i>I</i><sup>B</sup> (codominant)."),
("Hemizygous", "Having only one copy of a gene, e.g. X-linked genes in XY males."),
("Why are X-linked recessive traits more common in males?", "Males have one X; one recessive allele is enough to show the trait."),
("Can a father pass an X-linked trait to his son?", "No. Sons get their father's Y; daughters get his X."),
("Carrier mother &times; normal father (X-linked)", "&frac12; of sons affected; &frac12; of daughters carriers."),
("Examples of X-linked recessive traits", "Red-green colour blindness, hemophilia A, Duchenne muscular dystrophy."),
("Linked genes", "Genes close together on the same chromosome that tend to be inherited together."),
("Recombination frequency", "Recombinant offspring &divide; total offspring &times; 100."),
("Map unit (centimorgan)", "1% recombination frequency."),
("Sign of linkage in a dihybrid test cross", "Parental classes far exceed recombinant classes; chi-square rejects 1 : 1 : 1 : 1."),
("Maximum recombination frequency", "About 50%, the value for unlinked genes."),
("Polygenic inheritance", "Many genes with additive effects produce continuous, bell-shaped variation (height, skin colour)."),
("Phenotypic classes with 3 additive genes", "7 (0 to 6 dominant alleles)."),
("Non-nuclear inheritance", "Genes in mitochondria or chloroplasts are inherited through the egg's cytoplasm (maternally)."),
("Mitochondrial disease: affected father", "None of his children inherit it."),
("Linked vs sex-linked", "Linked = on the same chromosome as another gene. Sex-linked = on a sex chromosome."),
("Is incomplete dominance blending?", "No. The parental phenotypes reappear in the F<sub>2</sub>."),
("Reciprocal crosses differ: two causes", "Sex linkage (results depend on sex) or maternal/non-nuclear inheritance (results follow the mother)."),
("Quantitative clue to non-Mendelian inheritance", "A chi-square test shows observed ratios differ significantly from Mendelian predictions."),
("Gene order from distances 8, 14, 22", "The gene with the two short distances is in the middle (A&ndash;B&ndash;C)."),
]
