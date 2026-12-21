LESSON = 4
TOPICS = "5.5"
TITLE = "Environmental Effects on Phenotype"

CAN = [
    "Explain how the environment affects phenotype by changing which genes are expressed and how gene products work.",
    "Describe CED examples: hydrangea flower colour and soil pH, seasonal coat colour, temperature-dependent sex determination, height and nutrition, and crowding in aphids.",
    "Define phenotypic plasticity and a norm of reaction, and read a reaction-norm graph.",
    "Design an experiment (clones, common garden) that separates genetic from environmental effects.",
    "Explain why one genotype can produce several phenotypes, and why phenotypic plasticity can be adaptive.",
    "Distinguish an environmentally induced change from a heritable mutation.",
]

CHEAT = [
("The big equation", """<p style="text-align:center;font:800 11pt Inter;color:#0b5d6b;margin:2pt 0 4pt">Phenotype = Genotype + Environment (+ their interaction)</p>
<ul><li>The environment can switch genes on or off, change how fast enzymes work, or alter development through hormones.</li>
<li>Genotype sets the <b>range</b> of possible phenotypes; the environment picks a point within that range.</li></ul>"""),
("Key terms", """<ul><li><b>Phenotypic plasticity</b>: one genotype produces different phenotypes in different environments.</li>
<li><b>Norm of reaction</b>: the range of phenotypes a single genotype can produce across environments, usually plotted as a line graph.</li>
<li><b>Genotype &times; environment (G &times; E) interaction</b>: genotypes respond differently to the same change; the lines on a reaction-norm graph are not parallel and may cross.</li></ul>"""),
("CED examples to quote", """<ul>
<li><b>Hydrangea</b>: acidic soil &rarr; blue flowers; alkaline soil &rarr; pink. Soil pH changes aluminium uptake, which changes pigment colour.</li>
<li><b>Seasonal coat colour</b> (arctic fox, snowshoe hare): day length and temperature trigger white winter fur and brown summer fur.</li>
<li><b>Temperature-dependent sex determination</b> (many turtles, crocodilians): egg incubation temperature sets the sex.</li>
<li><b>Human height and weight</b>: nutrition and health affect how far the genetic potential is reached.</li>
<li><b>Aphids / water fleas</b>: crowding or predator chemicals induce wings or defensive helmets.</li>
<li><b>Himalayan rabbit, Siamese cat</b>: a temperature-sensitive pigment enzyme works only in the cool extremities.</li>
<li><b>PKU</b>: a low-phenylalanine diet prevents symptoms in <i>pp</i> individuals.</li></ul>"""),
("Reading a reaction-norm graph", """<ul><li>x-axis = environment; y-axis = phenotype; one line per genotype (clone).</li>
<li><b>Steep</b> line = very plastic; <b>flat</b> line = little plasticity.</li>
<li><b>Lines that cross</b> = G &times; E interaction: no genotype is &ldquo;best&rdquo; everywhere.</li></ul>"""),
("Experimental design", """<ul><li>Hold the <b>genotype</b> constant (clones, cuttings, inbred lines, identical twins) and vary the environment &rarr; differences are environmental.</li>
<li>Hold the <b>environment</b> constant (a common garden) and compare genotypes &rarr; differences are genetic.</li>
<li>Use replicates, controls, and one independent variable at a time.</li></ul>"""),
("Mnemonic", """<p><b>&ldquo;Genes load the gun; the environment pulls the trigger.&rdquo;</b> The genotype supplies the possibilities, and the environment decides which one is expressed.</p>"""),
("Exam traps", """<ul><li>A plastic change is <b>not</b> a mutation, and it is not passed to offspring through DNA. A hydrangea moved to new soil changes colour; its seeds are unchanged.</li>
<li>Plasticity is not evolution. Evolution is a change in allele frequencies in a population; plasticity happens within one lifetime.</li>
<li>&ldquo;Determined by genes&rdquo; does not mean the trait cannot change.</li></ul>"""),
("Evolution link", """<p>The <b>capacity</b> for plasticity is itself genetically based and can be favoured by natural selection. It is adaptive in changing environments: white winter fur gives camouflage on snow, and wings let aphids leave a crowded plant.</p>"""),
]

COMPARE = [
dict(title="Phenotypic Plasticity vs Genetic Adaptation", cols=["Phenotypic plasticity", "Genetic adaptation (evolution)"], rows=[
 ("Level", "One individual", "A population"),
 ("Time scale", "Within a lifetime (hours to seasons)", "Over generations"),
 ("Cause", "Environmental signals change gene expression", "Natural selection changes allele frequencies"),
 ("DNA sequence", "Unchanged", "Allele frequencies change; new alleles arise by mutation"),
 ("Reversible?", "Often (seasonal coat colour)", "Not within one individual"),
 ("Inherited?", "The induced phenotype is not passed on; the ability to respond is", "Yes"),
], same=["Both can give an organism a phenotype that suits its environment.", "Both depend on genes: plasticity relies on genes that respond to environmental cues."]),
dict(title="Temperature-Dependent vs Chromosomal Sex Determination", cols=["Temperature-dependent (TSD)", "Chromosomal (e.g. XX/XY)"], rows=[
 ("What decides sex", "Incubation temperature during a sensitive period", "Sex chromosomes inherited at fertilization"),
 ("When decided", "During embryonic development", "At fertilization"),
 ("Examples", "Many turtles, all crocodilians, some lizards", "Mammals (XY), birds (ZW), fruit flies (XY)"),
 ("Sex ratio", "Can swing widely with nest temperature", "About 1 : 1"),
 ("Risk under climate change", "High: warmer nests can produce one sex only", "Little direct effect"),
], same=["Both act by switching on gene pathways for testis or ovary development.", "Both give males and females from the same species' genome; the environment or chromosome is only the switch."]),
dict(title="Genetic vs Environmental Sources of Phenotypic Variation", cols=["Genetic variation", "Environmental variation"], rows=[
 ("Origin", "Different alleles (mutation, meiosis, fertilization)", "Different conditions: diet, temperature, pH, light, crowding"),
 ("Heritable?", "Yes", "No (the induced phenotype is not transmitted through DNA)"),
 ("How to detect", "Differences persist when organisms are raised in a common environment", "Genetically identical organisms differ when raised apart"),
 ("Example", "ABO blood type", "Hydrangea colour; height differences between identical twins raised apart"),
], same=["Both contribute to the phenotypic variation we see in a population.", "Most traits (especially polygenic ones) are shaped by both at once."],
 note="If an experiment varies genotype <i>and</i> environment together, you cannot tell which one caused the difference. Look for the controlled variable."),
dict(title="Environmentally Induced Change vs Mutation", cols=["Environmentally induced change", "Mutation"], rows=[
 ("What changes", "Gene expression or enzyme activity", "The DNA nucleotide sequence"),
 ("Trigger", "Temperature, pH, nutrition, day length, chemical cues", "Replication errors, mutagens (UV, chemicals)"),
 ("Reversible?", "Usually yes, if conditions change back", "No (except by rare repair or reverse mutation)"),
 ("Passed to offspring?", "No", "Yes, if it occurs in gamete-forming cells"),
 ("Example", "Dark fur grows on a shaved, chilled patch of Himalayan rabbit skin", "The allele for a heat-sensitive tyrosinase in Himalayan rabbits"),
], same=["Both can change an organism's phenotype.", "Both act through gene products (proteins)."]),
]

VISUAL = [
dict(title="Read the reaction-norm graph", img="rv4_norms.svg", width="82%", lines=2,
 intro="Cuttings from three plants (Clones 1&ndash;3) were grown in gardens at three elevations. Each clone's cuttings are genetically identical.",
 qs=["Identify the independent and dependent variables.", "Identify the clone with the least phenotypic plasticity. Justify your answer with data.",
     "Explain why the researchers used cuttings (clones) rather than seeds.", "Identify the tallest clone at low elevation and at high elevation. What does this show about the idea of a single &ldquo;best&rdquo; genotype?",
     "A student claims that the differences in height at each elevation are caused only by genotype. Evaluate the claim."],
 ans=["Independent: elevation (environment) of the garden. Dependent: mean mature plant height (cm).",
      "<b>Clone 3</b>: its height stays at about 28&ndash;30 cm at all three elevations (the flattest line).",
      "Clones are genetically identical, so differences among cuttings of one clone must be caused by the environment. Seeds would add genetic variation and confound the results.",
      "Low elevation: Clone 1 (52 cm). High elevation: Clone 2 (30 cm), with Clone 1 the shortest (12 cm). The lines cross (a G &times; E interaction), so no genotype is best in every environment.",
      "<b>Not supported.</b> Each clone's height changes with elevation although its genotype is constant, so the environment affects height. Genotype matters too, because the clones respond differently. Phenotype results from both."]),
dict(title="Interpret the sex-determination data", img="rv4_tsd.svg", width="82%", lines=2, newpage=True,
 intro="Eggs of two reptile species were incubated at controlled temperatures and the sex of the hatchlings was recorded.",
 qs=["Estimate the pivotal temperature (50% female) for each species.", "Describe how temperature affects sex in species Y.",
     "Nests of species X now average 29&nbsp;&deg;C. Predict the effect of a 2&nbsp;&deg;C warming on the population's sex ratio, and its long-term consequence.",
     "Explain why this is an example of the environment affecting phenotype.", "Propose one conservation action for species X, and explain how it would work."],
 ans=["Species X &asymp; <b>29&nbsp;&deg;C</b>; species Y &asymp; <b>31.5&nbsp;&deg;C</b>.",
      "Low temperatures give females; as temperature rises above about 30&nbsp;&deg;C, the proportion of females drops until only males hatch at about 34&nbsp;&deg;C.",
      "At 31&nbsp;&deg;C almost all hatchlings would be <b>female</b>. A shortage of males would reduce mating and the number of offspring, so the population could decline.",
      "The genotype is the same whatever the temperature; incubation temperature changes the expression of the genes that direct gonad development, and so determines the sex (the phenotype).",
      "Shade nests, or move some eggs to cooler sand or a hatchery at about 27&ndash;28&nbsp;&deg;C. This lowers incubation temperature below the pivotal temperature for some eggs, so males hatch and the sex ratio is restored."]),
]

LEVELS = [
("Foundation", "Recall and simple explanation", [
 dict(q="Define <i>phenotypic plasticity</i>.", lines=1, sol="The ability of one genotype to produce different phenotypes in different environments."),
 dict(q="Predict the flower colour of a hydrangea grown in acidic soil and in alkaline soil.", lines=1, sol="Acidic soil: <b>blue</b>. Alkaline soil: <b>pink</b>."),
 dict(q="Identical twins have the same genotype, yet one grows 6 cm taller. Give one possible explanation.", lines=1, sol="Environmental differences, such as nutrition, illness or hormone levels during growth, affected how far the shared genetic potential was reached."),
 dict(q="Explain the adaptive value of the arctic fox's white winter coat.", lines=1, sol="It camouflages the fox against snow, so it can approach prey without being seen and avoid predators. This increases survival and reproduction."),
 dict(q="What is shown on the axes of a reaction-norm graph?", lines=1, sol="x-axis: an environmental variable. y-axis: a phenotype. Each line shows one genotype."),
 dict(q="In temperature-dependent sex determination, what determines the sex of the offspring?", lines=1, sol="The <b>incubation temperature</b> of the egg during a sensitive developmental period."),
 dict(q="A hydrangea plant turns blue after being moved to acidic soil. Will its seeds produce blue-flowered plants in alkaline soil? Explain.", lines=1, sol="<b>No.</b> The colour change did not alter the DNA; the offspring's colour depends on the soil they grow in."),
 dict(q="Name a human genetic disorder whose phenotype can be prevented by changing the environment, and say how.", lines=1, sol="<b>PKU</b>: a diet low in phenylalanine prevents phenylalanine from building up and damaging the nervous system."),
]),
("Application", "Explain mechanisms and design tests", [
 dict(q="Himalayan rabbits are white with black ears, nose, paws and tail. Their pigment enzyme is inactive above about 34&nbsp;&deg;C. Explain the fur pattern.", lines=3,
  sol="The extremities lose heat fastest and are cooler than the body core. In these cool regions the temperature-sensitive enzyme is active and makes black pigment; in the warmer core it is inactive (denatured or misfolded), so the fur is white."),
 dict(q="A patch of white fur on a Himalayan rabbit's back is shaved, and an ice pack is held on the skin while the fur regrows. Predict the colour of the new fur and justify your prediction.", lines=2,
  sol="<b>Black.</b> Cooling the skin below the enzyme's threshold lets the pigment-producing enzyme work there. The genotype is unchanged; only the environment changed."),
 dict(q="When aphid colonies become crowded, mothers produce winged offspring; otherwise offspring are wingless. Explain how this plasticity is adaptive.", lines=2,
  sol="Wings are costly to make but allow dispersal. When crowded, food runs short, so winged offspring can fly to new host plants. When space is plentiful, wingless offspring put more energy into reproduction."),
 dict(q="Mountain and valley populations of a plant differ in height. Design an experiment to find out whether the difference is genetic or environmental.", lines=4,
  sol="<b>Common-garden experiment.</b> Collect seeds or cuttings from both populations and grow them side by side in the same controlled conditions (same soil, light, water, temperature), with many replicates. Measure mature height. If the difference remains, it is genetic. If it disappears, it was caused by the environment. A reciprocal transplant (growing each population at both sites) also reveals G &times; E interaction."),
 dict(q="Water fleas (<i>Daphnia</i>) grow a tall defensive &ldquo;helmet&rdquo; only when they detect chemicals released by predatory insects. Identify the signal and the response, and explain why the helmet is not grown all the time.", lines=3,
  sol="Signal: <b>predator chemical cues (kairomones)</b>. Response: altered gene expression during development produces a <b>helmet</b>, which makes the water flea harder to catch. A helmet costs energy and materials, which reduces reproduction, so producing it only when predators are present is favoured."),
 dict(q="Two genotypes of corn are grown at low and high nitrogen. Genotype 1 yields 4 and 9 tonnes/ha; genotype 2 yields 6 and 7 tonnes/ha. Describe the reaction norms, and say which genotype you would plant where.", lines=3,
  sol="Genotype 1 is highly plastic (steep line: 4 &rarr; 9). Genotype 2 changes little (6 &rarr; 7). The lines cross (G &times; E interaction). Plant <b>genotype 2 on low-nitrogen</b> farms and <b>genotype 1 on high-nitrogen</b> farms."),
]),
("AP Exam Level", "Data analysis, experimental design and justification: free-response style", [
 dict(q="""Two clones of <i>Daphnia</i> were raised with or without water that had held a predatory insect (the &ldquo;cue&rdquo;). Mean helmet height (&mu;m, &plusmn;2 SE<sub>x&#772;</sub>) was measured on 30 animals per group.
<table class="t data" style="margin:.06in auto"><thead><tr><th>Clone</th><th>No cue</th><th>Cue</th></tr></thead>
<tbody><tr><td>A</td><td>110 &plusmn; 6</td><td>210 &plusmn; 8</td></tr><tr><td>B</td><td>105 &plusmn; 5</td><td>118 &plusmn; 7</td></tr></tbody></table>
<ol type="a" class="sub"><li><b>Identify</b> the control group and <b>state</b> why clones were used.</li><li><b>Describe</b> the effect of the cue on each clone, using the error bars.</li>
<li><b>Explain</b> what the difference between the clones' responses shows about genotype and environment.</li><li>A lake has a growing insect-predator population. <b>Predict</b> how the frequency of clone A would change over several generations, and <b>justify</b> your prediction.</li></ol>""", lines=6,
  sol="""(a) Control: each clone raised <b>without the cue</b>. Clones are genetically identical, so differences within a clone are caused by the cue (environment).<br>
(b) Clone A: helmet height almost doubles (110 &rarr; 210 &mu;m). The &plusmn;2 SE intervals do not overlap, so the difference is statistically significant. Clone B: a small rise (105 &rarr; 118 &mu;m); the intervals (100&ndash;110 and 111&ndash;125) barely separate, so the effect is small and possibly not significant.<br>
(c) The clones respond differently to the same environment: a <b>genotype &times; environment interaction</b>. Plasticity itself (the ability to respond) differs between genotypes and so is genetically based.<br>
(d) Clone A should <b>increase</b> in frequency. With more predators, its large induced helmets would let more individuals survive and reproduce, so natural selection favours the plastic genotype."""),
 dict(q="""At one beach, the mean nest temperature of a sea turtle species and the percentage of female hatchlings were recorded:
<table class="t data" style="margin:.06in auto"><thead><tr><th>Decade</th><th>1990s</th><th>2000s</th><th>2010s</th><th>2020s</th></tr></thead>
<tbody><tr><td>Mean nest temperature (&deg;C)</td><td>29.1</td><td>29.6</td><td>30.4</td><td>31.0</td></tr><tr><td>Female hatchlings (%)</td><td>52</td><td>64</td><td>86</td><td>97</td></tr></tbody></table>
<ol type="a" class="sub"><li><b>Describe</b> the relationship shown by the data.</li><li><b>Explain</b> how temperature can determine sex when all embryos have the same kinds of genes.</li>
<li><b>Predict</b> one consequence for the population over the next 50 years, and <b>justify</b> it.</li><li><b>Propose</b> an experiment to find the pivotal temperature, and identify one variable to control.</li></ol>""", lines=6,
  sol="""(a) As nest temperature rises (29.1 &rarr; 31.0 &deg;C), the percentage of female hatchlings rises (52 &rarr; 97%): a strong positive relationship.<br>
(b) Temperature during a sensitive period changes the <b>expression</b> of the genes that direct gonad development (for example, the activity of the enzyme that converts testosterone to estrogen). Warmer eggs switch on the ovary pathway and cooler eggs the testis pathway, so the same genotype gives different phenotypes.<br>
(c) Very few males will be produced. Eventually too few males mate with the females, so egg fertility and the number of hatchlings fall and the <b>population may decline</b>, although older adult males survive for some years.<br>
(d) Incubate eggs from several clutches at a range of constant temperatures (e.g. 27&ndash;33 &deg;C in 0.5 &deg;C steps), then determine hatchling sex. The pivotal temperature is where 50% are female. Control: humidity, egg source (split each clutch among treatments) and incubation substrate."""),
 dict(q="""The tyrosinase enzyme of Himalayan rabbits was extracted and its activity measured at different temperatures:
<table class="t data" style="margin:.06in auto"><thead><tr><th>Temperature (&deg;C)</th><th>25</th><th>28</th><th>31</th><th>34</th><th>37</th></tr></thead>
<tbody><tr><td>Relative enzyme activity (%)</td><td>100</td><td>92</td><td>60</td><td>12</td><td>3</td></tr></tbody></table>
<ol type="a" class="sub"><li><b>Describe</b> the trend in the data.</li><li>Body-core skin is about 36 &deg;C and ear skin about 29 &deg;C. <b>Explain</b> the colour pattern of the rabbit using the data.</li>
<li><b>Predict</b> the fur colour of a Himalayan rabbit raised from birth in a warm room (about 35&nbsp;&deg;C), and <b>justify</b> it.</li><li><b>Explain</b> why the rabbit's offspring would still have the normal Himalayan pattern.</li></ol>""", lines=5,
  sol="""(a) Activity is highest at 25&nbsp;&deg;C and drops sharply above about 28&nbsp;&deg;C, to almost none at 37&nbsp;&deg;C.<br>
(b) At about 29&nbsp;&deg;C (ears) the enzyme is about 90% active, so black pigment forms. At about 36&nbsp;&deg;C (body) activity is about 5%, so almost no pigment forms and the fur is white.<br>
(c) <b>Mostly or entirely white</b>, even on the extremities. In a warm room the ears and paws would not cool enough for the enzyme to be active.<br>
(d) The warm room changed only the activity of the enzyme, not the DNA. The offspring inherit the same tyrosinase allele and develop the pattern their own body temperatures produce."""),
]),
]

CARDS = [
("Phenotypic plasticity", "One genotype produces different phenotypes in different environments."),
("Norm of reaction", "The range of phenotypes one genotype produces across environments (a line on a graph)."),
("Phenotype equation", "Phenotype = genotype + environment (+ G &times; E interaction)."),
("Hydrangea flower colour", "Acidic soil &rarr; blue; alkaline soil &rarr; pink. Same genotype."),
("Temperature-dependent sex determination", "Egg incubation temperature determines offspring sex (many turtles, crocodilians)."),
("Pivotal temperature", "The incubation temperature that produces a 1 : 1 sex ratio."),
("Arctic fox / snowshoe hare coat", "Day length and temperature trigger a white winter coat and a brown summer coat: seasonal camouflage."),
("Himalayan rabbit pattern", "A heat-sensitive pigment enzyme works only in the cool extremities, which turn black."),
("PKU and the environment", "A low-phenylalanine diet prevents symptoms in <i>pp</i> individuals."),
("Aphids and crowding", "Crowding induces winged offspring that can disperse to new plants."),
("<i>Daphnia</i> helmets", "Predator chemical cues induce defensive helmets."),
("Human height", "Polygenic, and also affected by nutrition and health."),
("How to show a difference is environmental", "Raise genetically identical organisms (clones) in different environments."),
("How to show a difference is genetic", "Raise different genotypes in a common environment (common garden)."),
("Crossing reaction-norm lines mean&hellip;", "A genotype &times; environment interaction; no genotype is best everywhere."),
("Steep vs flat reaction norm", "Steep = highly plastic; flat = little plasticity."),
("Are environmentally induced traits inherited?", "No. DNA is unchanged; only the capacity to respond is inherited."),
("Plasticity vs evolution", "Plasticity: one individual, one lifetime. Evolution: allele-frequency change in a population over generations."),
("How does the environment change phenotype?", "By altering gene expression or protein (enzyme) activity."),
("Is plasticity adaptive?", "Often: it matches the phenotype to the current conditions. The ability is heritable and can be selected."),
("Identical twins with different phenotypes show&hellip;", "The environment's effect, since their genotypes are the same."),
("Climate risk for TSD species", "Warmer nests skew sex ratios toward one sex."),
("Control variable in a plasticity experiment", "Genotype (use clones) and every environmental factor except the one being tested."),
("Mnemonic: genes and environment", "&ldquo;Genes load the gun; the environment pulls the trigger.&rdquo;"),
]
