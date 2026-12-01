L = {
 "KA6": ("Khan Academy · Grade 6", "https://www.khanacademy.org/math/cc-sixth-grade-math"),
 "KA7": ("Khan Academy · Grade 7", "https://www.khanacademy.org/math/cc-seventh-grade-math"),
 "KA8": ("Khan Academy · Grade 8", "https://www.khanacademy.org/math/cc-eighth-grade-math"),
 "ALG1": ("Khan Academy · Algebra 1", "https://www.khanacademy.org/math/algebra"),
 "ALG2": ("Khan Academy · Algebra 2", "https://www.khanacademy.org/math/algebra2"),
 "GEO": ("Khan Academy · Geometry", "https://www.khanacademy.org/math/geometry"),
 "TRIG": ("Khan Academy · Trigonometry", "https://www.khanacademy.org/math/trigonometry"),
 "PRE": ("Khan Academy · Precalculus", "https://www.khanacademy.org/math/precalculus"),
 "STATS": ("Khan Academy · Statistics & Probability", "https://www.khanacademy.org/math/statistics-probability"),
 "APSTATS": ("Khan Academy · AP Statistics", "https://www.khanacademy.org/math/ap-statistics"),
 "CALC": ("Khan Academy · AP Calculus AB", "https://www.khanacademy.org/math/ap-calculus-ab"),
 "FIN": ("Khan Academy · Financial Literacy", "https://www.khanacademy.org/college-careers-more/financial-literacy"),
 "CSP": ("Khan Academy · AP Computer Science Principles", "https://www.khanacademy.org/computing/ap-computer-science-principles"),
 "YOU": ("youcubed tasks", "https://www.youcubed.org/tasks/"),
 "DES": ("Desmos graphing calculator", "https://www.desmos.com/calculator"),
 "DESGEO": ("Desmos geometry", "https://www.desmos.com/geometry"),
 "GGB": ("GeoGebra", "https://www.geogebra.org"),
 "POLY": ("Polypad", "https://polypad.amplify.com"),
 "E180": ("Estimation 180", "https://estimation180.com"),
 "SEE": ("Seeing Theory (Brown University)", "https://seeing-theory.brown.edu"),
 "CODAP": ("CODAP data tool", "https://codap.concord.org"),
 "GAP": ("Gapminder Tools", "https://www.gapminder.org/tools"),
 "BLS": ("BLS CPI Inflation Calculator", "https://www.bls.gov/data/inflation_calculator.htm"),
 "INV": ("Investor.gov compound interest calculator", "https://www.investor.gov/financial-tools-calculators/calculators/compound-interest-calculator"),
 "IRS": ("IRS tax rates and brackets", "https://www.irs.gov/filing/federal-income-tax-rates-and-brackets"),
 "CEN": ("U.S. Census QuickFacts", "https://www.census.gov/quickfacts"),
 "GS": ("Graphing Stories", "https://graphingstories.com"),
 "VP": ("Visual Patterns", "https://www.visualpatterns.org"),
 "PHET": ("PhET simulations", "https://phet.colorado.edu"),
 "B3": ("3Blue1Brown · Essence of Calculus", "https://www.3blue1brown.com/topics/calculus"),
 "NN": ("Newport Numbers", "https://newportnumbers.substack.com"),
 "P1": ("Math Thinking Coach · Pillar 1: Estimation", "https://maththinkingcoach.substack.com/p/pillar-1-estimation"),
 "P2": ("Math Thinking Coach · Pillar 2: Statistics", "https://maththinkingcoach.substack.com/p/pillar-2-statistics"),
 "P3": ("Math Thinking Coach · Pillar 3: Probability", "https://maththinkingcoach.substack.com/p/pillar-3-probability"),
 "P4": ("Math Thinking Coach · Pillar 4: Prediction", "https://maththinkingcoach.substack.com/p/pillar-4-prediction"),
 "P5": ("Math Thinking Coach · Pillar 5: Optimization", "https://maththinkingcoach.substack.com/p/pillar-5-optimization"),
 "P6": ("Math Thinking Coach · Pillar 6: Algorithms", "https://maththinkingcoach.substack.com/p/pillar-6-algorithms"),
 "P7": ("Math Thinking Coach · Pillar 7: Decision Analysis", "https://maththinkingcoach.substack.com/p/pillar-7-decision-analysis"),
 "P8": ("Math Thinking Coach · Pillar 8: Game Theory", "https://maththinkingcoach.substack.com/p/pillar-8-game-theory"),
 "P99": ("Math Thinking Coach · When 99% Accurate Means About 9% Likely", "https://maththinkingcoach.substack.com/p/when-99-accurate-means-about-9-likely"),
 "Y1": ("Math Thinking Coach · youcubed Task 1: Four 4s", "https://maththinkingcoach.org/youcubed-task-1-four-4s.html"),
 "Y2": ("Math Thinking Coach · youcubed Task 2: Number Talk", "https://maththinkingcoach.org/youcubed-task-2-number-talk-18-5.html"),
 "Y3": ("Math Thinking Coach · youcubed Task 3: How Close to 100?", "https://maththinkingcoach.org/youcubed-task-3-how-close-to-100.html"),
 "Y4": ("Math Thinking Coach · youcubed Task 4: Squares to Stairs", "https://maththinkingcoach.org/youcubed-task-4-squares-to-stairs.html"),
 "Y5": ("Math Thinking Coach · youcubed Task 5: The Painted Cube", "https://maththinkingcoach.org/youcubed-task-5-the-painted-cube.html"),
 "Y6": ("Math Thinking Coach · youcubed Task 6: Taxicab", "https://maththinkingcoach.org/youcubed-task-6-taxicab.html"),
 "Y7": ("Math Thinking Coach · youcubed Task 7: 36 Fences", "https://maththinkingcoach.org/youcubed-task-7-36-fences.html"),
 "Y8": ("Math Thinking Coach · youcubed Task 8: Data Talks", "https://maththinkingcoach.org/youcubed-task-8-data-talks.html"),
}

RINGS = [
 ("Foundations", "The numbers right in front of you"),
 ("Everyday", "Your own week: shopping, time, phone, paycheck"),
 ("Citizen", "The news, the ballot, the town budget"),
 ("Career & College", "The job site and the first college course"),
 ("Specialist", "Inside a profession: nursing, engineering, business, research"),
 ("Frontier", "Calculus, research, and the edge of what's known"),
]

# Routes in order around the circle. grad = ring every student must reach.
ROUTES = [
 dict(id="Estimation", name="Estimation & Number Sense", short="Estimation", grad=3, pillar="Pillar 1: Estimation",
  why="Knowing whether a number is reasonable before you trust it. The first defense against being fooled.",
  rings=[
   ("Rounding, place value, big numbers", [
     ("About how many school buses would it take to carry every student in your school? Give a guess that's too low, one that's too high, and your best.", "E180"),
     ("How long is a million seconds? A billion seconds? Put both on a timeline of your life.", "P1"),
     ("Number Talk: work out 18 × 5 in your head, then find as many different ways as you can and draw each one.", "Y2"),
     ("Four 4s: using exactly four 4s and any operations, make every whole number from 1 to 20. Which ones are hardest?", "Y1")]),
   ("Mental math and quick checks", [
     ("Without a calculator: is 19% of 312 closer to 40, 60, or 80? Explain your shortcut.", "KA7"),
     ("A video file is 2.3 GB. Roughly how many fit on a 128 GB phone?", "E180"),
     ("Estimate how many people visit Newport on a summer Saturday. What would you need to count to find out?", "NN")]),
   ("Scale in the news", [
     ("A headline says a program costs $2 billion. Divide by the U.S. population to get dollars per person. Is it a lot?", "CEN"),
     ("Fermi problem: how many piano tuners work in Rhode Island? Write down every assumption in your chain.", "P1"),
     ("In scientific notation, how many orders of magnitude separate the federal budget from your town's budget?", "KA8")]),
   ("Reasonable ranges at work", [
     ("A contractor quotes 60 hours for a job. Build a reasonable range and name the assumption that matters most.", "P1"),
     ("A spreadsheet total shows 1.2 million where you expected about 120,000. Find the most likely error.", "E180"),
     ("A measurement is good to 0.1 mL. Why does reporting 4.36218 mL make no sense? (significant figures)", "KA8")]),
   ("Uncertainty and log scales", [
     ("If length and width are each off by up to 2%, about how uncertain is the area?", "DES"),
     ("Why is a magnitude 7 earthquake far more than 'a bit more' than a 6? Decibels and the Richter scale.", "ALG2"),
     ("Estimate your household's yearly electricity use in kWh, then check it against a real bill.", "P1")]),
   ("Models and sensitivity", [
     ("Estimate how long light takes to cross a computer chip, and explain why that limits chip speed.", "PHET"),
     ("Build a Fermi model in a spreadsheet and test which input moves the answer most (sensitivity analysis).", "P4"),
     ("A program takes 1 second for 1,000 items. Estimate 1,000,000 items if its work grows linearly, then quadratically.", "CSP")]),
  ]),
 dict(id="Proportion", name="Proportional Reasoning", short="Proportion", grad=3, pillar="Underlies every pillar",
  why="Ratios, rates, scale, and units: the single idea that shows up in more jobs than any other.",
  rings=[
   ("Ratios and unit rates", [
     ("A recipe for 4 uses 3 cups of flour. How much for 10 people? Show it with a ratio table.", "KA6"),
     ("Which is the better buy: 12 oz for $3.29 or 20 oz for $5.19?", "KA6"),
     ("Paint mixing: 2 parts blue to 3 parts yellow. Which other mixtures make the same green?", "YOU")]),
   ("Scale, maps, and units", [
     ("A map scale reads 1 inch : 2 miles. Measure the route from your house to the beach.", "KA7"),
     ("Convert 65 mph to feet per second. Is that faster than a sprinter?", "KA6"),
     ("From a table or graph, decide whether a relationship is proportional. Does the line pass through zero?", "KA7")]),
   ("Per-person and cost-per-unit", [
     ("Town A spends $40M on 25,000 residents; Town B spends $90M on 70,000. Who spends more per person?", "NN"),
     ("A car gets 32 mpg and gas is $3.40 a gallon. What is the cost per mile? For a 400-mile month?", "KA7"),
     ("A 6-ft person casts a 4-ft shadow while a tree casts 30 ft. How tall is the tree?", "GEO")]),
   ("Job-site proportions", [
     ("A dose is 15 mg per kg and the patient weighs 44 lb. Convert units and compute the dose.", "KA7"),
     ("A patio is 12 ft by 10 ft and 4 in thick. How many cubic yards of concrete should you order?", "KA7"),
     ("Scale a restaurant recipe from 8 servings to 120 and convert to pounds and quarts.", "KA6")]),
   ("Rates in a profession", [
     ("An IV delivers 1,000 mL over 8 hours with tubing of 15 drops per mL. Drops per minute?", "KA7"),
     ("A 48-tooth gear drives a 16-tooth gear. How do their speeds compare? (inverse proportion)", "ALG1"),
     ("Dilute a 40% solution to 15%. How much water per liter? Check it in a simulation.", "PHET")]),
   ("Scaling laws", [
     ("Why can't an ant be scaled up to elephant size? Area grows with k² and volume with k³.", "GEO"),
     ("Use only length and gravity to work out what a pendulum's period must depend on (dimensional analysis).", "PHET"),
     ("On a log–log graph, test whether metabolic rate grows like mass to the 3/4 power.", "DES")]),
  ]),
 dict(id="Money", name="Percent & Money", short="Percent & Money", grad=4, pillar="Pillar 7: Decision Analysis",
  why="Percent, interest, credit, and taxes. The route where people are most often taken advantage of, so everyone goes one ring farther.",
  rings=[
   ("Percent basics", [
     ("Find 10%, 5%, and 1% of $80, then build a 15% tip from those pieces.", "KA6"),
     ("A $40 shirt is 25% off, then 8% sales tax is added. What do you pay?", "KA7"),
     ("Plan a week's budget from a $150 part-time paycheck: needs, wants, savings.", "FIN")]),
   ("Change and interest", [
     ("A price rises from $50 to $60, then drops 20%. Is it back to $50? Why not?", "KA7"),
     ("Borrow $500 at 6% simple interest for 2 years. What do you owe?", "KA7"),
     ("Read a pay stub: gross vs. net pay. What percent went to taxes and deductions?", "FIN")]),
   ("Compounding and credit", [
     ("$1,000 at 7% for 40 years, vs. starting 10 years later. How big is the difference?", "INV"),
     ("A $2,000 credit card balance at 24% APR, paying $50 a month. How long to pay off, and how much interest?", "FIN"),
     ("What did $20 buy in 1990 compared with today?", "BLS")]),
   ("Contracts and taxes", [
     ("Car deal: 0% for 60 months, or $3,000 cash back with a 5.9% loan. Which costs less?", "FIN"),
     ("Explain why a raise never lowers your take-home pay under marginal tax brackets.", "IRS"),
     ("Unemployment goes from 4% to 5%. Did it rise 1 point or 25%? Why do both get reported?", "P2")]),
   ("Big financial decisions", [
     ("Monthly payment and total interest on a $400,000 mortgage at 6.5% for 30 years, vs. 15 years.", "FIN"),
     ("What is a 50% employer match on up to 6% of a $50,000 salary worth after 30 years?", "INV"),
     ("Food truck: markup vs. margin, and the break-even number of meals. Graph it.", "DES")]),
   ("The mathematics of finance", [
     ("Is $1 million in 20 years worth more than $400,000 today at 5%? (present value)", "ALG2"),
     ("Watch (1 + 1/n)^n approach e, and connect it to continuous compounding.", "PRE"),
     ("Derive the loan payment formula from a geometric series.", "ALG2")]),
  ]),
 dict(id="Linear", name="Linear Relationships", short="Linear", grad=3, pillar="Pillar 4: Prediction",
  why="Constant rates of change: the simplest models for predicting what comes next, and knowing when they break.",
  rings=[
   ("Patterns and rules", [
     ("A tile pattern grows each step. How many tiles in step 10? In step 100? Write the rule.", "VP"),
     ("A phone plan costs $20 plus $0.10 per text. Make a table, a graph, and a rule.", "KA8"),
     ("Sketch a graph of your distance from home on the walk to school.", "GS")]),
   ("Slope as a rate", [
     ("An 8-inch candle burns 0.5 inch per hour. When is it gone? Graph it.", "KA8"),
     ("A plumber charges $75 plus $60 an hour. The bill is $315. How many hours?", "ALG1"),
     ("Two plans: where do their lines cross, and what does that point mean for you?", "DES")]),
   ("Reading and fitting lines", [
     ("Interpret the slope and intercept of a news graph of wages vs. years of experience.", "ALG1"),
     ("Adult tickets $8, student $5. 300 sold for $1,950. How many of each?", "ALG1"),
     ("Fit a line to real data, make a prediction, and say how far you'd trust it.", "CODAP")]),
   ("Constraints and piecewise rules", [
     ("With $60 to spend on two items, graph every combination you can afford (inequalities).", "ALG1"),
     ("Ohm's law V = IR as a linear relationship. Explore it with a circuit simulation.", "PHET"),
     ("Graph a data plan with overage charges as a piecewise function.", "DES")]),
   ("Regression and systems", [
     ("Regression and residuals: what do r and r² actually tell you?", "APSTATS"),
     ("Maximize a small business's profit under several constraints (linear programming).", "P5"),
     ("Solve a three-ingredient mixing problem with a 3×3 system and matrices.", "PRE")]),
   ("Linear tools for nonlinear worlds", [
     ("Use a tangent line to estimate √4.1 without a calculator (linearization).", "CALC"),
     ("What does a 2×2 matrix do to the plane? Explore vectors and transformations.", "PRE"),
     ("Least squares: why the best-fit line minimizes squared error. See it move.", "DES")]),
  ]),
 dict(id="Change", name="Quadratic & Nonlinear Change", short="Nonlinear Change", grad=2, pillar="Pillar 5: Optimization",
  why="Curves, doubling, and decay. Everyone should recognize when change is not a straight line.",
  rings=[
   ("Growth that curves", [
     ("Squares to Stairs: staircases of 1, 3, 6, … squares. How does the pattern grow, and how many squares are in the 10th staircase?", "Y4"),
     ("A penny doubled every day for 30 days, or $10,000 today? Predict, then compute.", "KA8"),
     ("Sort situations into ones that make a line and ones that make a curve.", "DES"),
     ("The Painted Cube: a 3 × 3 × 3 cube is dipped in paint. How many small cubes have 3, 2, 1, or 0 painted faces? Then try 4 × 4 × 4.", "Y5")]),
   ("Linear vs. exponential", [
     ("Town A grows by 500 people a year; Town B grows 3% a year. Which is bigger after 50 years?", "ALG1"),
     ("A ball is thrown upward. Read its maximum height and landing time from the graph.", "PHET"),
     ("You have 100 ft of fence. Which rectangle encloses the most area?", "P5")]),
   ("Quadratics and decay", [
     ("Factor and solve quadratics, and connect the roots to the graph's x-intercepts.", "ALG1"),
     ("A medicine's level halves every 6 hours. How much remains after 24 hours?", "ALG2"),
     ("Move a parabola around with vertex form and watch what each number does.", "DES")]),
   ("Formulas and logarithms", [
     ("When does a thrown ball reach 20 ft? Quadratic formula and the discriminant.", "ALG1"),
     ("How many years to double at 6%? Solve with logs, then check the Rule of 72.", "ALG2"),
     ("Price vs. demand makes a parabola for revenue. Find the best price.", "P5")]),
   ("Function families as models", [
     ("Average cost per item as a rational function: end behavior and asymptotes.", "ALG2"),
     ("Model the tides at Newport Harbor as a sine curve.", "TRIG"),
     ("Logistic growth: why epidemics and new technologies level off.", "DES")]),
   ("Calculus", [
     ("The derivative as the slope of a curve: get velocity from position.", "CALC"),
     ("Design the can that holds 355 mL with the least metal (optimization with derivatives).", "CALC"),
     ("Area under a velocity curve equals distance: the idea behind integrals.", "B3")]),
  ]),
 dict(id="Shape", name="Shape & Space", short="Shape & Space", grad=2, pillar="Trades, design, and engineering",
  why="Measurement, geometry, and trigonometry: the math you can hold in your hands and build with.",
  rings=[
   ("Area, perimeter, and arrays", [
     ("With tiles, make shapes with the same area but different perimeters.", "POLY"),
     ("Find, measure, and classify angles in the room around you.", "GGB"),
     ("How Close to 100? Roll two dice, draw that array on a 10 × 10 grid, and try to fill the grid as close to 100 as you can.", "Y3"),
     ("36 Fences: you have 36 one-foot fence pieces. Which rectangular pen gives your animals the most room?", "Y7")]),
   ("Measuring real things", [
     ("Paint a room: wall area minus windows and doors, then gallons needed.", "KA7"),
     ("How much water fills a cylindrical pool or a soup can?", "KA8"),
     ("Is a '55-inch' TV really 55 inches? Use the Pythagorean theorem on its diagonal.", "KA8")]),
   ("Plans and coordinates", [
     ("Use the carpenter's 3-4-5 rule to square the corner of a deck.", "GEO"),
     ("Read a floor plan drawn to scale and find a room's real dimensions.", "KA7"),
     ("Distance and midpoint between two places on a coordinate map.", "GEO")]),
   ("Trades geometry", [
     ("Find a rafter's length from the roof pitch with right-triangle trig.", "TRIG"),
     ("Bigger tires, same odometer: how far off is the reading? (circumference)", "GEO"),
     ("How much sheet metal makes a cylindrical tank? (surface area and volume)", "GEO")]),
   ("Surveying, design, and proof", [
     ("Measure a distance across a pond you can't cross with the law of sines or cosines.", "TRIG"),
     ("Design a part for a 3D printer using transformations and symmetry.", "GGB"),
     ("Prove that the angles of any triangle sum to 180°.", "DESGEO")]),
   ("Vectors and rotation", [
     ("Add force vectors to find the load on a bridge truss.", "PHET"),
     ("The unit circle and radians: describing rotation.", "TRIG"),
     ("Trace an orbit with parametric or polar equations.", "DES")]),
  ]),
 dict(id="Algorithms", name="Algorithms & Optimization", short="Algorithms", grad=2, pillar="Pillars 5 & 6: Optimization, Algorithms",
  why="Step-by-step procedures and finding the best option: how computers, and good decisions, work.",
  rings=[
   ("Precise instructions", [
     ("Write instructions for making a sandwich, have someone follow them exactly, and find the bugs.", "P6"),
     ("Sort 10 cards into order and count your comparisons. Can you do it in fewer?", "P6"),
     ("Find the shortest route through a map of town.", "P5"),
     ("Taxicab: moving only right or down, how many different routes can a taxi take across a city grid? Find the pattern.", "Y6")]),
   ("Everyday algorithms", [
     ("Build a spreadsheet budget whose totals update themselves.", "FIN"),
     ("Draw a flowchart for deciding whether to take a loan.", "P6"),
     ("Guess a number from 1 to 1,000 in 10 tries or fewer. Why does halving work? (binary search)", "CSP")]),
   ("Rules that affect people", [
     ("Schedule a project whose tasks depend on each other. What is the critical path?", "P5"),
     ("Write a short program that shows compound interest growing year by year.", "CSP"),
     ("Test a simple scoring rule on sample data. Who gets flagged, and is it fair?", "P6")]),
   ("Tools for work", [
     ("Use a spreadsheet what-if analysis to plan the cheapest delivery route.", "P5"),
     ("Loops and recursion: generate the Fibonacci sequence.", "CSP"),
     ("Find and fix the bad rows in a messy real dataset.", "CODAP")]),
   ("Efficiency and simulation", [
     ("Find the shortest path through a network step by step (Dijkstra's algorithm).", "P5"),
     ("Compare a slow sort with a fast sort as the list grows (n² vs. n log n).", "CSP"),
     ("Simulate a checkout line in code to decide how many registers to open.", "CSP")]),
   ("How machines learn and secure", [
     ("Gradient descent: how a machine improves a model by going downhill on its error.", "P6"),
     ("Modular arithmetic and the idea behind public-key encryption.", "CSP"),
     ("Build a predictive model, then catch it overfitting.", "P4")]),
  ]),
 dict(id="Probability", name="Probability & Decisions", short="Probability", grad=3, pillar="Pillars 3, 7 & 8: Probability, Decisions, Game Theory",
  why="Chance, risk, and choosing well under uncertainty. Essential for health, money, and reading claims.",
  rings=[
   ("Chance and fairness", [
     ("Roll two dice 50 times. Which sum comes up most? Why?", "YOU"),
     ("Place everyday events on a line from impossible to certain.", "KA7"),
     ("Is this game fair? Test a variation of rock-paper-scissors.", "P8")]),
   ("Simulating chance", [
     ("Flip a virtual coin many times and watch experiment approach theory.", "SEE"),
     ("Find the chance of exactly 2 heads in 3 flips with a tree diagram.", "KA7"),
     ("What does a 30% chance of rain actually mean?", "P3")]),
   ("Risk in the headlines", [
     ("Is a $2 lottery ticket a good deal? Compute its expected value.", "STATS"),
     ("'Doubles your risk' from what to what? Relative vs. absolute risk.", "P7"),
     ("A test is 99% accurate for a rare condition. If you test positive, how likely is it you have it?", "P99")]),
   ("Decisions with stakes", [
     ("Choose an insurance deductible by comparing expected yearly cost.", "P7"),
     ("Draw a decision tree: take this job offer, or wait for a better one?", "P7"),
     ("Conditional probability from a two-way table of real data.", "STATS")]),
   ("Models of uncertainty", [
     ("Defect rates on an assembly line with the binomial distribution.", "APSTATS"),
     ("The prisoner's dilemma: why cooperation is hard, and how repeated games change it.", "P8"),
     ("Run a Monte Carlo simulation of a risky project's cost.", "P4")]),
   ("Reasoning with evidence", [
     ("Bayes' theorem: update a belief step by step as evidence arrives.", "SEE"),
     ("Markov chains: which Monopoly squares get landed on most?", "P3"),
     ("Expected utility and risk aversion: why people buy insurance and lottery tickets.", "P7")]),
  ]),
 dict(id="Statistics", name="Statistics & Data", short="Statistics", grad=3, pillar="Pillar 2: Statistics",
  why="Reading, questioning, and making claims from data. The backbone of informed citizenship.",
  rings=[
   ("Collecting and showing data", [
     ("Survey your class's favorite lunch and make a bar chart. What can't the chart tell you?", "KA6"),
     ("Mean vs. median allowance when one kid gets $100.", "KA6"),
     ("Make a dot plot of hours of sleep and describe its shape.", "CODAP"),
     ("Data Talks: look at a real graph for a minute. What do you notice? What do you wonder? What story might it tell?", "Y8")]),
   ("Comparing groups", [
     ("Notice and wonder about a real chart of countries over time.", "GAP"),
     ("Compare two classes' quiz scores with box plots.", "KA7"),
     ("Is a poll of 50 people at the beach representative of Newport? Why or why not?", "KA7")]),
   ("Questioning claims", [
     ("Find a misleading graph with a truncated axis and redraw it honestly.", "P2"),
     ("A poll says 52% ± 3. Is the race decided?", "STATS"),
     ("Ice cream sales and drownings rise together. Correlation or causation?", "STATS")]),
   ("Spread and evidence", [
     ("Which pizza place is more consistent on delivery time? Use standard deviation.", "STATS"),
     ("Use z-scores and the normal curve to find a height percentile.", "STATS"),
     ("Pull a real Census table and write a claim backed by evidence.", "CEN")]),
   ("Studies and inference", [
     ("Design a fair drug trial: control group, randomization, blinding.", "APSTATS"),
     ("Build a confidence interval by resampling (bootstrap).", "SEE"),
     ("60 heads in 100 flips. Is the coin fair? A hypothesis test.", "APSTATS")]),
   ("Research-level thinking", [
     ("Confounding and Simpson's paradox in a real dataset.", "APSTATS"),
     ("p-hacking and replication: why 1 in 20 'significant' results can be pure chance.", "P2"),
     ("Bayesian vs. frequentist intervals: two ways to express uncertainty.", "SEE")]),
  ]),
]

PLANS = [
 ("Graduation (everyone)", "The Citizen Horizon: numerate enough to vote, borrow, and read the news without being fooled.", "grad"),
 ("Military & ASVAB", "Arithmetic reasoning, measurement, and algebra at enlistment-test depth.", {"Estimation":4,"Proportion":4,"Money":4,"Linear":4,"Change":3,"Shape":4,"Algorithms":3,"Probability":3,"Statistics":3}),
 ("Skilled trades", "Construction, electrical, mechanics: proportion and geometry go deep.", {"Estimation":4,"Proportion":5,"Money":4,"Linear":4,"Change":3,"Shape":5,"Algorithms":3,"Probability":3,"Statistics":3}),
 ("Culinary & business", "Scaling, costing, margins, and reading sales data.", {"Estimation":4,"Proportion":5,"Money":5,"Linear":4,"Change":3,"Shape":3,"Algorithms":4,"Probability":4,"Statistics":4}),
 ("Health & nursing", "Dosage, rates, decay, and reading research.", {"Estimation":4,"Proportion":5,"Money":4,"Linear":4,"Change":4,"Shape":3,"Algorithms":3,"Probability":4,"Statistics":5}),
 ("Humanities, law & social science", "Evidence, risk, and argument from data.", {"Estimation":4,"Proportion":4,"Money":5,"Linear":4,"Change":3,"Shape":2,"Algorithms":3,"Probability":5,"Statistics":5}),
 ("Engineering & physical science", "The advanced path: through precalculus into calculus.", {"Estimation":5,"Proportion":6,"Money":4,"Linear":6,"Change":6,"Shape":6,"Algorithms":5,"Probability":5,"Statistics":5}),
 ("Data, computing & research", "The advanced path for statistics, probability, and code.", {"Estimation":5,"Proportion":5,"Money":5,"Linear":6,"Change":5,"Shape":4,"Algorithms":6,"Probability":6,"Statistics":6}),
]

# (big idea, common mistake to watch for) per ring, rings 1-6
COACH = {
 "Estimation": [
  ("A good estimate comes from a reasonable chain of steps and reference points, not a lucky guess.", "guessing a number with no reference point, or skipping the too-low and too-high bounds"),
  ("Round to friendly numbers first, then adjust; the estimate tells you whether an exact answer is believable.", "rounding everything in the same direction and not noticing the error piling up"),
  ("Big numbers only mean something when compared: per person, per year, or against something familiar.", "treating a million and a billion as roughly the same size"),
  ("A range with its key assumption named is more useful than one confident number.", "reporting false precision, or never checking the order of magnitude"),
  ("Errors grow when you multiply, and log scales like decibels and Richter multiply rather than add.", "thinking each step on a log scale adds a fixed amount instead of multiplying"),
  ("A model is only as good as its most sensitive assumption, so test which input matters most.", "changing several inputs at once, so you can't tell which one moved the answer"),
 ],
 "Proportion": [
  ("Ratios stay equivalent when you multiply both parts by the same number.", "adding the same amount to both parts (2:3 becoming 4:5)"),
  ("Units are part of the number; carry them through and cancel them like factors.", "multiplying when a conversion calls for dividing"),
  ("Dividing by population or quantity makes unequal things comparable.", "comparing raw totals instead of per-person or per-unit amounts"),
  ("Write units at every step; dimensional analysis catches errors before they matter.", "forgetting to convert pounds to kilograms or inches to feet before computing"),
  ("Some quantities rise together (direct) and some move opposite (inverse); decide which before computing.", "treating an inverse relationship as if it were direct"),
  ("When length scales by k, area scales by k² and volume by k³.", "assuming length, area and volume all scale by the same factor"),
 ],
 "Money": [
  ("Percent means 'per hundred,' and 10% and 1% are building blocks for any percent.", "moving the decimal point the wrong way"),
  ("A percent is always a percent of something; when the base changes, up 20% and down 20% don't cancel.", "assuming equal percent increases and decreases cancel out"),
  ("Compounding grows on itself, so time matters more than almost anything else.", "computing interest only on the original amount"),
  ("Compare the total cost over the life of a deal, not the monthly payment or the headline rate.", "believing a higher tax bracket taxes all of your income at the higher rate"),
  ("Small differences in rate over long periods become large differences in dollars.", "comparing loans by monthly payment alone"),
  ("Money now and money later are different quantities; discounting puts them on the same scale.", "treating future dollars as worth the same as today's"),
 ],
 "Linear": [
  ("Adding the same amount each step makes a straight-line pattern, and a rule finds any step without counting.", "counting up step by step instead of writing a rule"),
  ("Slope is a rate (so much per one unit) and the intercept is where you start.", "mixing up which number is the rate and which is the starting value"),
  ("Every point on a line is a solution; where two lines cross, both conditions are true at once.", "trusting a trend line far beyond the data it came from"),
  ("Inequalities describe whole regions of possibilities, not single answers.", "forgetting to flip the inequality sign when multiplying or dividing by a negative"),
  ("A best-fit line summarizes data, and its residuals show what it misses.", "reading a strong correlation as proof of cause"),
  ("Zoomed in close, almost any smooth curve looks like a line, which is why linear tools work everywhere.", "using a linear approximation far from the point where it was made"),
 ],
 "Change": [
  ("If the step-to-step differences change, the pattern isn't linear.", "assuming every growing pattern grows by a constant amount"),
  ("Linear growth adds the same amount; exponential growth multiplies by the same factor, and eventually exponential wins.", "judging by the first few steps, when linear is still ahead"),
  ("A quadratic's roots are where its graph crosses zero, and half-life means repeated halving.", "subtracting half the original amount each period instead of halving what's left"),
  ("Logarithms undo exponents; they answer 'how many times do I multiply?'", "sign errors in the quadratic formula, or treating log(a + b) as log a + log b"),
  ("Each function family has a signature shape, so choose the model whose shape matches the situation.", "forcing an exponential model onto something that levels off"),
  ("The derivative measures an instantaneous rate of change, and the integral adds that change up.", "confusing a function's value with its rate of change"),
 ],
 "Shape": [
  ("Area counts the squares inside and perimeter measures the boundary; they can change independently.", "assuming the same area means the same perimeter"),
  ("Real measuring jobs are area or volume problems plus decisions about waste and rounding up.", "mixing square and cubic units, or rounding down when you must buy enough"),
  ("The Pythagorean theorem turns a right angle into a measuring tool.", "using a² + b² = c² when the triangle isn't right or c isn't the longest side"),
  ("Trig ratios connect angles to side lengths, so you can measure what you can't reach.", "mixing up the opposite and adjacent sides"),
  ("A proof explains why something must always be true, not just that it worked in examples.", "treating a few measured examples as proof"),
  ("Vectors carry both size and direction, and adding them combines both.", "adding the sizes directly when the directions differ"),
 ],
 "Algorithms": [
  ("An algorithm must be precise enough that someone following it literally gets it right.", "skipping steps that seem obvious to you"),
  ("Good algorithms shrink the problem fast; halving beats checking one at a time.", "guessing randomly instead of using what each guess tells you"),
  ("A rule applied to people carries the choices of whoever wrote it, so test who it helps and who it hurts.", "assuming a rule is fair because it's a formula"),
  ("Break a big problem into repeatable steps a spreadsheet or computer can do.", "building a loop with no clear stopping condition"),
  ("How an algorithm's work grows with input size matters more than its speed on small inputs.", "judging an algorithm only by a small example"),
  ("Machines 'learn' by repeatedly adjusting to reduce error, and they can fit noise if no one checks.", "judging a model only by how well it fits the data it was trained on"),
 ],
 "Probability": [
  ("Some outcomes are more likely because more combinations produce them.", "thinking every sum of two dice is equally likely"),
  ("Short runs are noisy; long runs settle toward the theoretical probability.", "the gambler's fallacy: expecting a coin to 'make up' for a streak"),
  ("Always ask 'out of how many?' Base rates and absolute numbers change the story.", "ignoring how rare a condition is when reading a test's accuracy"),
  ("Expected value weighs each outcome by its probability; good decisions compare those weighted outcomes.", "looking only at the best case or the worst case"),
  ("Probability models (binomial, simulation, games) let you reason about many trials at once.", "assuming one trial's result reveals the long-run rate"),
  ("Evidence should change a belief by an amount that depends on how surprising the evidence is.", "treating P(A given B) as the same as P(B given A)"),
 ],
 "Statistics": [
  ("A graph or an average summarizes data, and it always leaves something out.", "using the mean when an outlier makes the median a better summary"),
  ("Compare both center and spread, and ask who was included in the data.", "generalizing from a sample that doesn't represent the population"),
  ("Before believing a claim, check the axes, the margin of error, and whether something else explains it.", "reading correlation as causation"),
  ("Spread tells you how much to trust a typical value, and z-scores let you compare across scales.", "describing data by its average alone"),
  ("Random assignment is what lets you claim cause; intervals and tests measure uncertainty.", "thinking a p-value is the probability that the hypothesis is true"),
  ("Hidden variables and many tries can create convincing patterns that aren't real.", "trusting one significant result without asking how many were tried"),
 ],
}

def coach_prompt(rt, k):
    focus, probs = rt["rings"][k-1]
    big, watch = COACH[rt["id"]][k-1]
    lines = [f"You are my math thinking coach. I'm working on {rt['name']}, Ring {k} ({RINGS[k-1][0]}): {focus}.",
             "", f"My {NUM[len(probs)]} problems:"]
    for j, (t, _) in enumerate(probs, 1):
        lines.append(f"{j}. {t}")
    lines += ["",
      "Coach me this way:",
      "- Don't give me answers. Start by asking what I notice and what I'd estimate.",
      "- Give one hint at a time, smallest first. If I ask for the answer, ask me to try one more step; after two honest tries, show me only the next step.",
      "- When I get one right, ask me to explain why, and to check it a second way.",
      f"- Watch for this common mistake: {watch}.",
      f"- The big idea I should leave with: {big}",
      "- When I finish, ask me to explain the big idea in my own words, then give me one new problem like these to prove I've got it.",
      ]
    if (rt["id"], k) in FURTHER:
        lines.append("- " + FURTHER[(rt["id"], k)])
    lines.append("Keep your replies short and plain, and ask me one question at a time.")
    return "\n".join(lines)

NUM = {3: "three", 4: "four"}
FURTHER = {
 ("Change", 1): "If I finish early, take the Painted Cube further: write a rule for each kind of small cube in an n × n × n cube, and say which counts grow like lines, squares, and cubes.",
 ("Shape", 1): "If I finish early, take 36 Fences further: what if one side of the pen is a barn wall, or the pen doesn't have to be a rectangle?",
}
